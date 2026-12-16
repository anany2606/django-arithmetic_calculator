# Django Arithmetic Calculator

A web calculator built with Django that accepts two numbers and an operation (`Add`, `Sub`, `Mul`, `Div`), validates input, handles division by zero, and displays the formatted result.

## Concepts Covered
- Handling GET and POST requests in Django views
- Reading and validating `request.POST` input
- Serving custom CSS for form and result pages

## Getting Started

### 1. Create and activate a virtual environment
```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate
```

### 2. Install dependencies
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Apply migrations
```bash
python manage.py migrate
```

### 4. Run the development server
```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Notes
- Supports integer and decimal values and guards against invalid input or division by zero.
- This project is part of a Django learning and practice collection.
