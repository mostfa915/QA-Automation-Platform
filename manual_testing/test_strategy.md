# Test Strategy

## Objectif
Valider les parcours essentiels de l'application QA Demo et réduire le risque de régression.

## Périmètre inclus
- Disponibilité et page d'accueil
- Inscription et validation des champs
- Connexion et authentification JWT
- Accès au profil protégé
- Création, consultation et suppression des tâches
- Contrôle d'accès entre utilisateurs

## Hors périmètre
- Paiement, emails réels, montée en charge distribuée
- Audit de sécurité intrusif
- Compatibilité exhaustive avec tous les appareils

## Types de tests
Smoke, fonctionnels, négatifs, API, UI automatisés, régression, performance et scan passif de sécurité.

## Environnements
Local : Python 3.11+, SQLite, navigateur Chromium.
CI : Ubuntu, Python 3.11.

## Critères d'entrée
Application installée, dépendances disponibles, environnement de test isolé.

## Critères de sortie
Tous les tests bloquants passent, aucun défaut critique/ouvert connu, rapport conservé.

## Risques
Données de test persistantes, dépendances externes, différences navigateur/OS.
Mitigation : base temporaire par test, versions fixées, exécution CI.
