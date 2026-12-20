# Ambient Workspace Generator

A beginner-friendly Flask + HTML + CSS + JavaScript project. The workspace generator uses rule-based UI logic; no AI API key is needed.

## Folder structure

```text
ambient_workspace_generator/
├── app.py
├── requirements.txt
├── README.md
├── templates/index.html
└── static/
    ├── css/style.css
    └── js/main.js
```

## Run in VS Code (Windows)

1. Extract the ZIP and open the `ambient_workspace_generator` folder in VS Code (**File → Open Folder**).
2. Open **Terminal → New Terminal**.
3. Create a virtual environment: `py -m venv venv`
4. Activate it in PowerShell: `.\venv\Scripts\Activate.ps1` (or in Command Prompt: `venv\Scripts\activate.bat`).
5. Install Flask: `python -m pip install -r requirements.txt`
6. Start the app: `python app.py`
7. Open `http://127.0.0.1:5000` in your browser.
8. Stop the server with **Ctrl+C** in the terminal.

## Features
- Focus, Relax, Creative and Study moods.
- Rainy, Forest, Sunny and Night surroundings.
- Morning, Afternoon, Evening and Night lighting choices.
- Background ambience selection.
- Flask `/generate` route returns the matching preset as JSON.
- JavaScript updates the preview without reloading the page.
- Dark/light theme toggle.
- Save, reload and remove favorites using browser LocalStorage.

The ambience dropdown is a setting label only; it does not stream audio. Favorites are stored in the current browser, not in a server database. Flask's built-in server is for development.
Project Status: Successfully uploaded to GitHub.