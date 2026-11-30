# PyCalc v1 : rapport du 30 novembre 2026

Livraison partielle : item_001 terminé et clôturé. La limite d'un périmètre
par exécution réserve les items 002 à 006 aux prochaines exécutions, dans l'ordre.
La tâche globale reste en cours (17 %).

- Fonctionnel : projet uv verrouillé, paquet `src/pycalc`, lancement sans fenêtre
  par `uv run python -m pycalc`, dépendance CustomTkinter, pytest et Ruff.
  Le point d'entrée est encore vide ; aucun calcul n'est disponible.
- Vérifications Linux Python 3.14.4 et Windows Python 3.14.7 :
  synchronisation verrouillée, pytest (1 test réussi sur chaque système),
  lint Ruff et formatage réussis. Le test lance le paquet installé hors du dépôt.
- Copie Windows : `C:\Users\Paul\dev\pycalc-build`, prête pour la suite.
- Exécutable prévu : `dist/PyCalc.exe`. Absent à ce stade ; taille et temps
  de démarrage non mesurés. Construction Windows prévue à l'item_005.
- Smoke test du calcul `sqrt(2)*pi` : non exécuté, dépend des items 002 et 005.
- Contrôles manuels restants pour Paul après livraison de l'interface : lisibilité
  à 420×560, couleurs, raccourcis, presse-papiers, fenêtre toujours au premier plan,
  historique et réglages après relancement, ouverture par double-clic sans Python.
- Décisions : Python ≥3.14, paquet src installé avec Hatchling, dépendances
  reproductibles par `uv.lock`, test de démarrage indépendant de l'affichage.
  Travail sur `main`, commits locaux uniquement.

Prochaine étape : `item_002_interpreter_core_with_python_console_semantics`.
