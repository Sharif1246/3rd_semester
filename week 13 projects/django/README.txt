DJANGO PROJECTS

Both folders are separate Django projects. They use Django templates with
plain HTML and do not depend on JavaScript, CSS frameworks, or external data.

For either project, open its folder in a terminal and run:
    python -m venv .venv
    .venv\Scripts\python.exe -m pip install -r requirements.txt
    .venv\Scripts\python.exe manage.py migrate
    .venv\Scripts\python.exe manage.py runserver

Then visit http://127.0.0.1:8000/ in a browser. Stop the local server with
Ctrl+C in the terminal.
