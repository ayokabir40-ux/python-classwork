# 🐍 Python Classwork Projects

A collection of Python GUI desktop applications built with **Tkinter** and **MySQL**, developed as part of my Computer Engineering coursework at **Afe Babalola University (ABUAD)**.

---

## 📁 Projects Overview

### 🧮 Calculator Apps
Two versions of a fully functional desktop calculator.

| File | Description |
|------|-------------|
| `gui.py` | Basic calculator — compact 4×4 grid layout |
| `workplace.py` | Enhanced calculator — responsive full-screen layout (360×640), with improved error handling |

**Features:**
- Addition, Subtraction, Multiplication, Division
- Modulus operation
- Backspace and Clear functions
- Decimal point support

---

### 💸 Loan Calculator Apps
A loan repayment calculator with 25% annual interest rate.

| File | Description |
|------|-------------|
| `loanapp.py` | Base version — no database, red theme |
| `loansql.py` | Cleaned-up version — same as above |
| `loan2.py` | Full version — purple theme + MySQL database integration |

**Formula used:**
```
Total Repayment = Amount + (Amount × 0.25 × Duration in Years)
```

**Features:**
- Name, Amount, Gender, and Duration inputs
- Yearly and monthly repayment breakdown
- MySQL database logging (loan2.py)

---

### 🎓 Student Registration Form
A simple student data entry form with database storage.

| File | Description |
|------|-------------|
| `student.py` | Tkinter form — collects Name, Department, and Level, saves to MySQL |

**Features:**
- Input validation
- Success/error message popups via `messagebox`
- MySQL database integration

---

### 🗄️ Database Utilities

| File | Description |
|------|-------------|
| `indexdb.py` | Connects to MySQL and fetches all records from a `Python` table |
| `indexdb2.py` | Takes user input and inserts a record into the `Python` table |
| `index.py` | JSON ↔ Pickle serialization experiment |

---

## 🛠️ Technologies Used

- **Python 3**
- **Tkinter** — GUI framework
- **pymysql** — MySQL database connector
- **MySQL** — Local relational database
- **JSON / Pickle** — Data serialization

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/YourUsername/python-classwork.git
cd python-classwork
```

### 2. Install dependencies
```bash
pip install pymysql
```

### 3. Set up MySQL database
Run these SQL commands in MySQL Workbench or your terminal:
```sql
CREATE DATABASE classwork;
USE classwork;

CREATE TABLE Python (Id INT, Name VARCHAR(50), Country VARCHAR(50));
CREATE TABLE loanapp (name VARCHAR(50), amount FLOAT, Gender VARCHAR(20), Duration INT);
CREATE TABLE student (name VARCHAR(50), Department VARCHAR(50), level VARCHAR(20));
```

### 4. Configure database credentials
In any file that connects to MySQL, update the connection settings:
```python
conn = pymysql.connect(
    host='127.0.0.1',
    user='root',
    passwd='your_password_here',  
    database='classwork',
    port=3306
)
```

### 5. Run any app
```bash
python gui.py        # Basic calculator
python workplace.py  # Enhanced calculator
python loanapp.py    # Loan calculator (no DB)
python loan2.py      # Loan calculator (with DB)
python student.py    # Student registration
```

---

## 📸 App Previews

> _Screenshots coming soon_

---

## 🚀 Future Improvements

- [ ] Move database credentials to environment variables
- [ ] Add input validation across all forms
- [ ] Add a "View Records" screen to display saved data
- [ ] Package apps into standalone `.exe` files using PyInstaller

---

## 👤 Author

**Ayo Muhammadkabir Ayodeji**  
Computer Engineering Student — Afe Babalola University (ABUAD)  
📧 ayokabir40@gmail.com  
🔗 [GitHub](https://github.com/YourUsername)

---

## 📄 License

This project is for educational purposes. Feel free to reference or build on it.
