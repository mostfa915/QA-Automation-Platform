import os
import subprocess
import sys
import time
import urllib.request
import pytest


@pytest.fixture(scope="session")
def live_server():
    process = subprocess.Popen([
        sys.executable, "-m", "uvicorn", "app.main:app",
        "--host", "127.0.0.1", "--port", "8765"
    ], env={**os.environ, "SECRET_KEY": "qa-test-only-secret-key-not-for-production"})
    url = "http://127.0.0.1:8765"
    for _ in range(40):
        try:
            urllib.request.urlopen(url + "/health", timeout=1)
            break
        except Exception:
            time.sleep(0.5)
    else:
        process.terminate()
        raise RuntimeError("Demo application did not start")
    yield url
    process.terminate()
    process.wait(timeout=10)
