# Flask Projekt — Einrichtung (Conda)

Dieses Verzeichnis enthält eine Flask-Anwendung. Die Anleitung hier beschreibt die Verwendung von Conda mit einer Umgebung namens `env` und Python 3.13.

Schnelle Schritte (macOS, zsh):

1. Ins Projektverzeichnis wechseln:

   cd "/Users/konak/HTW/Vorlesungen/WS2025/Media Programming WS2025/Tools/Flask"

2. Environment mit Conda erstellen (falls noch nicht vorhanden):

   conda create -y -n env python=3.13 -c conda-forge

3. Environment aktivieren:

   conda activate env

4. (Optional) Flask-App starten (Beispiel):

   # Falls app.py eine Flask-App mit `app` exportiert
   export FLASK_APP=app.py
   flask run

5. `requirements.txt` erzeugen / aktualisieren (aus der aktiven Umgebung):

   pip freeze > requirements.txt

Erstellte/aktualisierte Dateien:

- `env/` — Conda‑Environment (Pfad: `conda env list` zeigt es an)
- `requirements.txt` — installierte Pakete und Versionen (via `pip freeze`)

Hinweis: Um die Conda‑Umgebung zu verlassen, `conda deactivate` eingeben.

Falls du statt Conda lieber ein klassisches venv verwenden willst, kann ich das auch wieder so anlegen (Name `env` statt `venv`).
