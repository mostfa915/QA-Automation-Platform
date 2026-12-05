# Security testing

1. Démarrer l'application localement.
2. Lancer un scan OWASP ZAP Baseline (passif) selon la commande du README principal.
3. Examiner les alertes, vérifier les faux positifs et consigner les preuves.
4. Tester manuellement les contrôles d'accès et l'expiration des tokens.

Ne pas lancer de scan actif ou de test intrusif sur une cible sans autorisation écrite.
Ne jamais committer de vrais secrets. La clé JWT de démonstration doit être remplacée avant tout déploiement.
