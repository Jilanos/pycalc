# PyCalc v1 : rapport du 30 novembre 2026

Livraison des items 001 à 006 : console Python, fenêtre sombre CustomTkinter,
historique de 500 saisies, réglages persistants, exécutable Windows et README.
Expressions, affectations, blocs, `_`, print, erreurs, reset, copie du résultat,
interruption et fenêtre toujours au premier plan sont disponibles.

- Exécutable local : `dist/PyCalc.exe` ; copie Windows :
  `C:\Users\Paul\dev\pycalc-build\dist\PyCalc.exe`. Aucun Python requis pour l’utiliser.
- Taille : **13 177 193 octets (12,57 Mio)**. Démarrage jusqu’à fenêtre visible :
  **0,797 s** ; lancement/calcul/arrêt headless : **1,288 s**. Une mesure locale
  par cas, extraction onefile comprise ; ce ne sont pas des garanties de performance.
- Smoke test réussi sans Python dans le PATH : `sqrt(2)*pi` donne
  **4.442882938158366** sur stdout et fichier UTF-8 ; division par zéro : code 1 ;
  ouverture et fermeture réelles de la fenêtre avec sauvegarde des réglages réussies.
- Vérifications finales : Windows Python 3.14.7, **14 tests réussis** ; Linux
  Python 3.14.4, **11 tests réussis**, tests Tk ignorés car Tk absent sur Linux.
  Ruff, formatage et contrat de langue passent. Capture : `docs/pycalc-windows.png`.
  Preuves du build : `docs/build-windows.json` et `docs/build-windows.log`.
- À vérifier manuellement par Paul : confort à 420×560 et au redimensionnement,
  lisibilité/couleurs, vraies touches Enter/Shift+Enter/Up/Down/Ctrl+C,
  presse-papiers vers une autre application, priorité au premier plan,
  position après redémarrage et double-clic dans l’Explorateur.
  Les widgets et le lancement sont automatisés ; ces contrôles visuels restent ouverts.
- Décisions : Python 3.14, moteur `InteractiveConsole`, CustomTkinter,
  math/cmath/statistics préchargés, historique/réglages JSON dans AppData,
  aucune sauvegarde des variables. Délai coopératif de 5 s : les boucles Python
  s’interrompent ; un appel natif bloqué doit rendre la main. Build PyInstaller
  Windows onefile/windowed, icône et ressources embarquées. Pas de pip au runtime.
- Travail sur `main`, un commit local après chaque item ; aucun push.
  La dérogation du propriétaire autorise l’enchaînement du plan complet.
