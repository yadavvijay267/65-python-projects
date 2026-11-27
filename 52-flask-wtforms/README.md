# Flask-WTForms

## What It Does
Course login project using Flask-WTF and Flask-Bootstrap: a validated login form (email format required, password minimum 8 characters). Correct demo credentials show the success (top secret) page; wrong credentials show the access-denied page; invalid input shows inline validation errors.

Demo credentials: `admin@email.com` / `12345678`

## How to Run
```bash
pip install -r requirements.txt
python main.py
# open http://127.0.0.1:5000/ and click Login
```

## Requirements
Python 3.10+, packages in `requirements.txt`: flask, flask-wtf, bootstrap-flask, email-validator.
