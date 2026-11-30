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

## v1.1 — 30 novembre 2026

- Sélecteur soleil/lune, utilisable au clic et avec Espace ; thème sauvegardé.
  Les couleurs des saisies, résultats et erreurs suivent le thème immédiatement.
- Panneau d’aide à droite, ouvert par Help ou F1, avec recherche, sections et
  insertion de l’exemple dans l’éditeur. Les **39 exemples** couvrent tous les
  sujets demandés et passent chacun dans une session moteur neuve.
- Boutons Clear, Copy, Reset et Stop arrondis, contour fin, icône, survol,
  focus clavier et infobulles. Deux colonnes à 420 px, quatre sur une fenêtre
  plus large. Stop rouge actif pendant le calcul uniquement.
- Exécutable reconstruit avec le script existant et Windows Python **3.14.7** :
  `dist/PyCalc.exe`, également dans `C:\Users\Paul\dev\pycalc-build\dist\PyCalc.exe`.
  Taille : **13 186 904 octets (12,58 Mio)**. Fenêtre visible en **1,035 s** ;
  lancement/calcul/arrêt headless : **1,176 s**. Mesures locales uniques,
  extraction onefile comprise.
- Smoke test sans Python dans le PATH réussi : `sqrt(2)*pi` retourne
  **4.442882938158366**, sortie et fichier UTF-8 vérifiés ; division par zéro
  retourne le code 1 ; fenêtre réelle ouverte puis fermée avec réglages sauvés.
  Preuves : `docs/build-windows.json` et `docs/build-windows.log`.
- Windows : **57 tests réussis**, dont widgets, persistance du thème,
  recherche/insertion/F1, largeur avec DPI Windows, focus/infobulles et Stop.
  Linux : **51 tests réussis**, tests Tk ignorés car Tk absent.
  Ruff, formatage, contrat de langue et validations Logics passent.
- Captures réelles avec panneau ouvert, vérifiées visuellement :
  `docs/pycalc-v1.1-light.png` et `docs/pycalc-v1.1-dark.png`.
  README et script de capture mis à jour ; captures avec réglages temporaires.
- À vérifier manuellement par Paul : confort des deux thèmes sur son écran,
  navigation physique Tab/Espace/F1 et saisie Shift+Enter, agrément des
  infobulles, redimensionnement et déplacement entre écrans à DPI différents,
  presse-papiers vers une autre application, double-clic de l’exe dans l’Explorateur.
- Quatre items livrés dans l’ordre, un commit local par item sur `main`.
  Aucun remote, aucun push. Dérogation propriétaire appliquée à toute la v1.1.
