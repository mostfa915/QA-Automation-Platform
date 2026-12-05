# QA Automation Platform

Projet portfolio de Quality Assurance couvrant les tests manuels, API, UI, performance, sécurité et CI/CD.
Le dépôt contient une petite application FastAPI de démonstration afin que les tests soient exécutables immédiatement.

## Stack
- Python 3.11+
- FastAPI + SQLite
- Pytest + Requests (tests API)
- Playwright (tests UI)
- k6 (performance)
- OWASP ZAP baseline (scan passif)
- GitHub Actions

## Démarrage rapide

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell : .venv\Scripts\Activate.ps1

pip install -r requirements.txt
uvicorn app.main:app --reload
```

Application : http://127.0.0.1:8000  
Documentation API : http://127.0.0.1:8000/docs

Dans un autre terminal, avec l'environnement virtuel activé :

```bash
pytest -v
```

## Tests UI Playwright

```bash
pip install -r requirements-ui.txt
playwright install chromium
uvicorn app.main:app --reload
```

Dans un second terminal :

```bash
pytest -v ui_tests
```

## Tests de performance

Installer k6 puis lancer l'application :

```bash
k6 run performance/load_test.js
```

## Scan de sécurité passif

Avec Docker installé et l'application démarrée :

```bash
docker run --rm --network host -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py \
  -t http://127.0.0.1:8000 -r reports/zap-report.html
```

Le scan baseline est passif. N'effectue jamais de scan actif sur un système sans autorisation.

## Structure

```text
app/                 Application FastAPI de démonstration
api_tests/           Tests API automatisés avec pytest
ui_tests/            Tests navigateur avec Playwright
manual_testing/      Plan, scénarios, cas de test et modèle de bug
performance/         Script k6
security/             Consignes OWASP ZAP
.github/workflows/   Pipeline CI GitHub Actions
reports/              Emplacement des rapports
```

## Périmètre fonctionnel testé
- Création d'un compte
- Connexion et émission d'un token
- Consultation du profil protégé
- Création, consultation et suppression de tâches
- Validation des entrées et refus des accès non authentifiés

## Notes
- Application pédagogique : ne pas utiliser en production.
- La base SQLite est créée automatiquement dans `qa_demo.db`.
- Les données de test sont isolées dans une base temporaire pour les tests API.
- Les rapports générés localement ne sont pas inclus dans Git.
