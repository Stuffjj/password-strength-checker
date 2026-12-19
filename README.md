
# Password Strength Checker

A Python-based cybersecurity web application that analyzes password strength, detects common password patterns, identifies weak passwords, and provides security recommendations.

## 1. Project Overview

Password Strength Checker is designed to help users understand password security and identify weaknesses in their passwords.

The application uses the zxcvbn password estimation library, custom pattern detection, and a common password database to evaluate password strength.

It also maintains analysis history using SQLite without storing actual passwords.

## 2. Features

- Password strength analysis using zxcvbn.
- Five password strength levels.
- Interactive password strength meter.
- Show and hide password functionality.
- Repeated character detection.
- Sequential number detection.
- Keyboard pattern detection.
- Common password detection.
- Personalized security recommendations.
- Analysis history using SQLite.
- About page with project information.
- Responsive web interface.
- Automated testing using pytest.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| Flask-SQLAlchemy | Database integration |
| SQLite | Store analysis history |
| HTML5 | Web page structure |
| CSS3 | User interface styling |
| JavaScript | Frontend interactions |
| zxcvbn | Password strength estimation |
| pytest | Automated testing |

## 4. Project Structure

```text
password-strength-checker/
|
|-- analyzer/
|   |-- __init__.py
|   |-- password_checker.py
|   |-- pattern_detector.py
|   |-- suggestions.py
|   |-- common_password_detector.py
|
|-- database/
|   |-- __init__.py
|   |-- models.py
|
|-- data/
|   |-- common_passwords.txt
|
|-- templates/
|   |-- index.html
|   |-- about.html
|   |-- history.html
|
|-- static/
|   |-- css/
|   |   |-- style.css
|   |-- js/
|       |-- script.js
|
|-- tests/
|   |-- test_app.py
|   |-- test_password_checker.py
|   |-- test_patterns.py
|
|-- instance/
|-- app.py
|-- config.py
|-- requirements.txt
|-- README.md
|-- .gitignore
```

## 5. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/password-strength-checker.git
```

### Step 2: Navigate to the Project Directory

```bash
cd password-strength-checker
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python app.py
```

### Step 7: Open in Browser

```text
http://127.0.0.1:5000
```

## 6. Testing

Run the complete automated test suite:

```bash
python -m pytest -v
```

Current test results:

```text
17 passed
```

The tests cover:

- Password strength analysis.
- Pattern detection.
- Web page routes.
- Password analysis API.
- Database record creation.
- Verification that raw passwords are not stored.

## 7. Security and Privacy

- Actual passwords are not stored in the database.
- Only password analysis results are recorded.
- Common password checks help identify weak choices.
- The project is intended for educational and cybersecurity learning purposes.

Important: Use test passwords only. Do not enter your real personal passwords into this educational application.

## 8. Screenshots

### Home Page
![Home Page](screenshots/home.png)

### Analysis History
![Analysis History](screenshots/history.png)

### About Page
![About Page](screenshots/about.png)
## 9. Project Objective

The main objective is to develop a practical cybersecurity application that demonstrates password security analysis, pattern detection, database integration, web development, and automated software testing.

## 10. Developer

**Project:** Password Strength Checker

**Domain:** Cybersecurity

**Programming Language:** Python

**Framework:** Flask

---

If you find this project useful, consider giving the repository a star!
