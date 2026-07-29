# PYTHON-PASSWORD-STRENGTH-CHECKER IN PYTHON BY SAAD QURESHI
# 🔐 Python Password Strength Checker

A simple Python application that checks the strength of a password based on common security standards. It helps users create stronger passwords by evaluating different security factors and classifying passwords as **Weak**, **Medium**, or **Strong**.

---

## 📌 Features

- ✅ Checks password length
- ✅ Detects uppercase letters
- ✅ Detects lowercase letters
- ✅ Detects numbers
- ✅ Detects special characters
- ✅ Classifies password strength
- ✅ Provides user-friendly output
- ✅ Beginner-friendly Python project

---

## 🚀 Technologies Used

- Python 3.x
- Regular Expressions (`re` module)

---

## 📂 Project Structure

```
Python-Password-Strength-Checker/
│
├── password_strength_checker.py
├── README.md
└── requirements.txt (optional)
```

---

## ⚙️ Installation

1. Clone the repository

```bash
git clone https://github.com/yourusername/Python-Password-Strength-Checker.git
```

2. Navigate to the project folder

```bash
cd Python-Password-Strength-Checker
```

3. Run the program

```bash
python password_strength_checker.py
```

---

## 💻 Example

### Input

```
Enter Password: Admin@123
```

### Output

```
Password Strength: Strong ✅
```

---

### Weak Password Example

**Input**

```
abc123
```

**Output**

```
Password Strength: Weak ❌
```

---

### Medium Password Example

**Input**

```
Password123
```

**Output**

```
Password Strength: Medium ⚠️
```

---

## 📋 Password Strength Criteria

| Criteria | Description |
|----------|-------------|
| Length | Minimum 8 characters |
| Uppercase | At least one uppercase letter |
| Lowercase | At least one lowercase letter |
| Number | At least one digit |
| Special Character | At least one symbol (!@#$%^&*) |

---

## 🎯 Strength Levels

| Score | Strength |
|-------|----------|
| 0–2 | Weak ❌ |
| 3–4 | Medium ⚠️ |
| 5 | Strong ✅ |

---

## 🔒 Why Use Strong Passwords?

Strong passwords help protect your accounts from:

- Brute Force Attacks
- Dictionary Attacks
- Credential Stuffing
- Unauthorized Access
- Identity Theft

---

## 📸 Sample Output

```
=====================================
 Password Strength Checker
=====================================

Enter Password: Admin@123

Password Strength: Strong ✅

✔ Length Check
✔ Uppercase Letter
✔ Lowercase Letter
✔ Number
✔ Special Character
```

---

## 📈 Future Improvements

- GUI using Tkinter
- Password Generator
- Password Breach Detection
- Password Entropy Calculation
- Password Suggestions
- Dark Mode GUI
- Export Report

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---



## 👨‍💻 Author

**Saad Qureshi**

If you like this project, don't forget to ⭐ star the repository!
