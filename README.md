# QA Automation Platform

**Plateforme de démonstration QA Engineering & Test Automation**

Projet portfolio couvrant l'ensemble du cycle de validation logicielle : tests manuels, automatisation API et UI, performance, sécurité et intégration continue (CI/CD).

L'application FastAPI intégrée permet d'exécuter les scénarios de tests sur un environnement de démonstration.

## Résultats validés

| Indicateur | Résultat |
|---|---:|
| Tests automatisés | **47 réussis** |
| Tests échoués | **0** |
| Couverture de `app/main.py` | **100 %** |
| Outil de test | Pytest |
| Tests navigateur | Playwright |
| Analyse de sécurité | OWASP ZAP Baseline |
| Tests de performance | k6 |

> La couverture de 100 % concerne exclusivement `app/main.py`, et non l'ensemble du dépôt. Résultats issus de la dernière exécution locale validée.

## Compétences démontrées

- **API Testing :** validation des endpoints, authentification JWT et gestion des erreurs.
- **UI Automation :** scénarios navigateur avec Playwright.
- **Security Testing :** tests de sécurité applicatifs et analyse passive OWASP ZAP.
- **Performance Testing :** scénarios de charge avec k6.
- **Test Reporting :** rapports HTML et Allure.
- **CI/CD :** automatisation des vérifications avec GitHub Actions.

## 1. Stack technique

| Domaine | Technologies |
|---|---|
| Langage | Python 3.11+ |
| Backend | FastAPI |
| Base de données | SQLite |
| Tests API | Pytest, Requests |
| Tests UI | Playwright |
| Rapports HTML | pytest-html |
| Rapports avancés | Allure Report |
| Performance | k6 |
| Sécurité | OWASP ZAP Baseline |
| CI/CD | GitHub Actions |
| Gestion de versions | Git, GitHub |

## 2. Structure du projet

```text
QA-Automation-Platform/
│
├── app/                 Application FastAPI
│   └── main.py
│
├── api_tests/           Tests API automatisés
│
├── ui_tests/            Tests UI avec Playwright
│
├── manual_testing/      Documentation des tests manuels
│   ├── test_strategy.md
│   ├── test_plan.md
│   ├── test_cases.csv
│   └── bug_report_template.md
│
├── performance/         Tests de performance
│   └── load_test.js
│
├── security/            Documentation OWASP ZAP
│
├── reports/             Rapports de tests générés
│   ├── html/
│   ├── allure-results/
│   └── allure-report/
│
├── .github/
│   └── workflows/       Pipeline GitHub Actions
│
├── requirements.txt
├── requirements-ui.txt
├── pytest.ini
└── README.md
```

## 3. Récupération du projet

Cloner le dépôt :

```bash
git clone https://github.com/mostfa915/QA-Automation-Platform.git
cd QA-Automation-Platform
```

Dans GitHub Codespaces, si le projet est déjà ouvert :

```bash
cd /workspaces/QA-Automation-Platform
```

## 4. Préparation de l'environnement

Créer un environnement virtuel :

```bash
python -m venv .venv
```

Activer l'environnement sous Linux/macOS :

```bash
source .venv/bin/activate
```

Sous Windows PowerShell :

```powershell
.venv\Scripts\Activate.ps1
```

Mettre pip à jour :

```bash
python -m pip install --upgrade pip
```

Installer les dépendances principales :

```bash
pip install -r requirements.txt
```

Installer les dépendances UI :

```bash
pip install -r requirements-ui.txt
```

Installer Chromium pour Playwright :

```bash
python -m playwright install chromium
```

## 5. Lancement de l'application

Démarrer le serveur FastAPI :

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Accès à l'application :

```text
http://127.0.0.1:8000
```

Documentation interactive de l'API :

```text
http://127.0.0.1:8000/docs
```

Vérification de l'état de l'application :

```text
http://127.0.0.1:8000/health
```

Arrêter le serveur avec `Ctrl + C`.

## 6. Tests API avec Pytest

Les tests API vérifient notamment :

- Le fonctionnement du endpoint de santé.
- La création d'un compte.
- L'authentification et l'émission d'un token.
- La consultation du profil protégé.
- La gestion des tâches.
- La validation des entrées.
- Le refus des accès non authentifiés.

Exécuter les tests API :

```bash
python -m pytest api_tests -v
```

## 7. Tests UI avec Playwright

Playwright permet de simuler les interactions d'un utilisateur avec l'application dans un navigateur Chromium.

Installer les dépendances si nécessaire :

```bash
pip install -r requirements-ui.txt
python -m playwright install chromium
```

Exécuter les tests UI :

```bash
python -m pytest ui_tests -v
```

Le fichier `ui_tests/conftest.py` gère le démarrage du serveur utilisé par les tests UI sur le port 8765.

Il n'est donc pas nécessaire de démarrer manuellement un deuxième serveur pour cette suite.

## 8. Exécution complète des tests

Exécuter les tests API et UI :

```bash
python -m pytest api_tests ui_tests -v
```

## 9. Génération des rapports HTML et Allure

Créer les dossiers de rapports :

```bash
mkdir -p reports/html reports/allure-results
```

Exécuter les tests et générer les rapports :

```bash
python -m pytest api_tests ui_tests -v \
  --html=reports/html/qa-report.html \
  --self-contained-html \
  --alluredir=reports/allure-results
```

Les résultats sont enregistrés dans :

- Rapport HTML : `reports/html/qa-report.html`
- Résultats Allure : `reports/allure-results/`

## 10. Génération du rapport Allure

Générer le rapport HTML Allure :

```bash
npx --yes allure-commandline generate reports/allure-results \
  --clean \
  -o reports/allure-report
```

Le rapport final se trouve dans :

```text
reports/allure-report/index.html
```

### Consultation dans GitHub Codespaces

Démarrer un serveur HTTP :

```bash
python -m http.server 5050 \
  --directory reports/allure-report \
  --bind 0.0.0.0
```

Ensuite :

1. Ouvrir l'onglet **Ports** de Codespaces.
2. Repérer le port `5050`.
3. Cliquer sur **Open in Browser**.

Arrêter le serveur avec `Ctrl + C`.

## 11. Tests de performance avec k6

Le projet contient un scénario de test de charge :

```text
performance/load_test.js
```

Après installation de k6 et démarrage de l'application :

```bash
k6 run performance/load_test.js
```

Les tests permettent d'observer le comportement de l'application sous charge.

## 12. Scan de sécurité avec OWASP ZAP

Le projet utilise OWASP ZAP Baseline pour effectuer une analyse passive.

Avec Docker installé et l'application démarrée :

```bash
mkdir -p reports

docker run --rm --network host -t \
  ghcr.io/zaproxy/zaproxy:stable \
  zap-baseline.py \
  -t http://127.0.0.1:8000 \
  -r reports/zap-report.html
```

Le rapport est généré dans :

```text
reports/zap-report.html
```

**Important :** le scan baseline est passif. Ne jamais effectuer de scan actif sur un système sans autorisation explicite.

## 13. Intégration continue avec GitHub Actions

Le pipeline CI est défini dans :

```text
.github/workflows/qa.yml
```

Il permet d'automatiser les contrôles et les tests lors des événements GitHub configurés.

Pour consulter les résultats :

1. Ouvrir le dépôt GitHub.
2. Aller dans l'onglet **Actions**.
3. Sélectionner le workflow QA.
4. Examiner les étapes et les résultats.

## 14. Périmètre fonctionnel testé

L'application de démonstration couvre les fonctionnalités suivantes :

- Création d'un compte.
- Connexion et émission d'un token.
- Consultation du profil protégé.
- Création de tâches.
- Consultation des tâches.
- Suppression de tâches.
- Validation des entrées.
- Refus des accès non authentifiés.

## 15. Résultats des tests

Lors de la dernière exécution validée :

| Indicateur | Dernier résultat validé |
|---|---:|
| Tests automatisés | 47 réussis |
| Tests échoués | 0 |
| Couverture de `app/main.py` | 100 % |

La couverture de 100 % concerne uniquement `app/main.py`, et non l’ensemble du dépôt.

Les résultats peuvent évoluer selon les modifications du projet et les nouvelles exécutions.

## 16. Commandes Git et sauvegarde GitHub

Vérifier les modifications :

```bash
git status
```

Ajouter les fichiers modifiés :

```bash
git add .
```

Créer un commit :

```bash
git commit -m "Update QA documentation and automation reports"
```

Envoyer les modifications vers GitHub :

```bash
git push origin main
```

Vérifier l'état final :

```bash
git status
```

## 17. Notes importantes

- Application pédagogique destinée aux démonstrations et aux tests, pas à une utilisation en production.
- La base SQLite est créée automatiquement dans `qa_demo.db`.
- Les données de test API sont isolées dans une base temporaire.
- Les rapports générés localement ne sont pas nécessairement versionnés dans Git.
- Les tests UI nécessitent Chromium et Playwright.
- Les tests de performance nécessitent k6.
- Les scans OWASP ZAP doivent être réalisés uniquement sur des systèmes autorisés.

---

**QA Automation Platform**  
*Portfolio Project – Software Quality Assurance & Test Automation*