from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
import sqlite3
from fastapi.openapi.docs import get_redoc_html
import os
from typing import Optional

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel, Field

DB_PATH = Path(__file__).resolve().parent.parent / "qa_demo.db"
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
TOKEN_MINUTES = 30
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

app = FastAPI(title="QA Demo API", version="1.0.0", redoc_url=None)
app.mount("/static", StaticFiles(directory=Path(__file__).resolve().parent / "static"), name="static")
@app.get("/redoc", include_in_schema=False)
def redoc():
    return get_redoc_html(
        openapi_url=app.openapi_url,
        title=f"{app.title} - ReDoc",
        redoc_js_url="https://cdn.jsdelivr.net/npm/redoc@2.2.0/bundles/redoc.standalone.js",
        redoc_favicon_url="",
        with_google_fonts=False,
    )

@app.middleware("http")
async def security_headers(request, call_next):
    response = await call_next(request)

    is_docs = request.url.path in {
        "/docs",
        "/redoc",
        "/docs/oauth2-redirect",
    }

    if is_docs:
        csp = (
            "default-src 'self'; "
            "script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; "
            "style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://fonts.googleapis.com; "
            "img-src 'self' data:; "
            "font-src 'self' data: https://fonts.gstatic.com; "
            "connect-src 'self'; "
            "object-src 'none'; "
            "base-uri 'self'; "
            "frame-ancestors 'none'; "
            "form-action 'self'"
        )
    else:
        csp = (
            "default-src 'self'; "
            "script-src 'self'; "
            "style-src 'self'; "
            "object-src 'none'; "
            "base-uri 'self'; "
            "frame-ancestors 'none'; "
            "form-action 'self'"
        )

    headers = {
        "Content-Security-Policy": csp,
        "X-Frame-Options": "DENY",
        "X-Content-Type-Options": "nosniff",
        "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
        "Cross-Origin-Opener-Policy": "same-origin",
        "Cross-Origin-Resource-Policy": "same-origin",
        "Referrer-Policy": "strict-origin-when-cross-origin",
        "Cache-Control": "no-store",
    }

    if not is_docs:
        headers["Cross-Origin-Embedder-Policy"] = "require-corp"

    for name, value in headers.items():
        response.headers[name] = value

    return response


@contextmanager
def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db():
    with connect() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )""")
        db.execute("""CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            owner_id INTEGER NOT NULL REFERENCES users(id)
        )""")


@app.on_event("startup")
def startup():
    if not SECRET_KEY:
        raise RuntimeError("SECRET_KEY environment variable is required")
    init_db()


class RegisterInput(BaseModel):
    email: str = Field(min_length=5, max_length=120)
    password: str = Field(min_length=8, max_length=72)


class TaskInput(BaseModel):
    title: str = Field(min_length=1, max_length=120)


def create_token(user_id: int):
    exp = datetime.now(timezone.utc) + timedelta(minutes=TOKEN_MINUTES)
    return jwt.encode({"sub": str(user_id), "exp": exp}, SECRET_KEY, algorithm=ALGORITHM)


def current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = int(payload["sub"])
    except (JWTError, KeyError, ValueError):
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    with connect() as db:
        user = db.execute("SELECT id, email FROM users WHERE id = ?", (user_id,)).fetchone()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return dict(user)


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!doctype html><html><head><title>QA Demo</title></head>
    <body>
      <h1>QA Automation Demo</h1>
      <p id="status">Application is running</p>
      <form id="register" method="post">
        <input name="email" type="email" placeholder="Email" required />
        <input name="password" type="password" placeholder="Password" required />
        <button type="submit">Register</button>
      </form>
      <p id="result" aria-live="polite"></p>
      <script src="/static/register.js" defer></script>
    </body></html>
    """


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/auth/register", status_code=201)
def register(payload: RegisterInput):
    with connect() as db:
        exists = db.execute("SELECT id FROM users WHERE email = ?", (payload.email.lower(),)).fetchone()
        if exists:
            raise HTTPException(status_code=409, detail="Email already registered")
        cur = db.execute(
            "INSERT INTO users(email, password_hash) VALUES (?, ?)",
            (payload.email.lower(), pwd_context.hash(payload.password))
        )
        user_id = cur.lastrowid
    return {"id": user_id, "email": payload.email.lower()}


@app.post("/api/auth/login")
def login(form: OAuth2PasswordRequestForm = Depends()):
    with connect() as db:
        user = db.execute("SELECT * FROM users WHERE email = ?", (form.username.lower(),)).fetchone()
    if not user or not pwd_context.verify(form.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    return {"access_token": create_token(user["id"]), "token_type": "bearer"}


@app.get("/api/auth/me")
def me(user=Depends(current_user)):
    return user


@app.get("/api/tasks")
def list_tasks(user=Depends(current_user)):
    with connect() as db:
        rows = db.execute(
            "SELECT id, title, completed FROM tasks WHERE owner_id = ? ORDER BY id",
            (user["id"],)
        ).fetchall()
    return [dict(row) for row in rows]


@app.post("/api/tasks", status_code=201)
def create_task(payload: TaskInput, user=Depends(current_user)):
    with connect() as db:
        cur = db.execute(
            "INSERT INTO tasks(title, owner_id) VALUES (?, ?)",
            (payload.title, user["id"])
        )
        task_id = cur.lastrowid
    return {"id": task_id, "title": payload.title, "completed": 0}


@app.delete("/api/tasks/{task_id}", status_code=204)
def delete_task(task_id: int, user=Depends(current_user)):
    with connect() as db:
        cur = db.execute(
            "DELETE FROM tasks WHERE id = ? AND owner_id = ?",
            (task_id, user["id"])
        )
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")
    return None
