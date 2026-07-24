# 📇 Contact Management System

[![Python Version](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-complete-brightgreen.svg)]()
[![PEP8](https://img.shields.io/badge/code%20style-PEP8-orange.svg)](https://www.python.org/dev/peps/pep-0008/)

> A professional, menu-driven **Contact Management System** built entirely with Python — 
> designed as part of **The Developers Arena Python Internship (Week 3)**.

---

## 📋 Project Description

The **Contact Management System** is a console-based Python application that allows users to efficiently manage their contacts. It provides full **CRUD** (Create, Read, Update, Delete) functionality, **JSON-based data persistence**, **CSV export**, and **contact statistics** — all wrapped in a clean, beginner-friendly menu interface.

This project demonstrates core Python programming concepts including functions, dictionaries, file handling, exception handling, regular expressions, and modular design.

---

## ✨ Features

| # | Feature | Description |
|---|---------|-------------|
| 1 | **Add New Contact** | Add contacts with Name, Phone, Email, Address, and Group |
| 2 | **Search Contact** | Case-insensitive partial search across contact names |
| 3 | **Update Contact** | Modify phone, email, address, or group for existing contacts |
| 4 | **Delete Contact** | Remove contacts with confirmation prompt |
| 5 | **Display All Contacts** | Professional table view of all contacts |
| 6 | **Export to CSV** | Export all contacts to a CSV file with headers |
| 7 | **Contact Statistics** | View total contacts, group-wise counts, recently updated |
| 8 | **Exit** | Gracefully exit the application |

### Additional Features

- ✅ **Input Validation** — Phone, email, name, and group validation with meaningful error messages
- ✅ **JSON Persistence** — All contacts are automatically saved to and loaded from `contacts_data.json`
- ✅ **Duplicate Prevention** — No duplicate contact names allowed
- ✅ **Error Handling** — Comprehensive `try-except` blocks prevent crashes
- ✅ **Modular Design** — Each function has a single responsibility
- ✅ **PEP-8 Compliant** — Clean, readable code with proper docstrings and comments

---

## 🛠️ Installation

### Prerequisites

- **Python 3.x** installed on your system
- No external dependencies required (uses only Python Standard Library)

### Steps

1. **Clone the repository** (or download the source files):

   ```bash
   git clone https://github.com/yourusername/contact-management-system.git
   cd contact-management-system
   ```

2. **(Optional) Create a virtual environment:**

   ```bash
   python -m venv venv
   source venv/bin/activate    # On Linux/Mac
   venv\Scripts\activate       # On Windows
   ```

3. **Run the application:**

   ```bash
   python contacts_manager.py
   ```

---

## 🚀 How to Run

```bash
# Run the main application
python contacts_manager.py

# Run the test suite
python -m unittest test_contacts.py -v

# Or with coverage
pip install coverage
coverage run -m unittest test_contacts.py
coverage report -m
```

---

## 📁 Project Structure

```
week3-contact-manager/
│
├── contacts_manager.py      # Main application — all core functionality
├── test_contacts.py         # Unit tests (unittest framework)
├── contacts_data.json       # Auto-generated JSON data file
├── contacts_export.csv      # Auto-generated CSV export file
├── README.md                # Project documentation (this file)
├── requirements.txt         # Python dependencies
├── .gitignore               # Git ignore rules
├── report.tex               # LaTeX report for Overleaf
└── screenshots/             # Application screenshots
    └── (captured images)
```

---

## 🧠 Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3.x** | Core programming language |
| **JSON** | Data persistence and storage |
| **CSV** | Data export functionality |
| **Regular Expressions (re)** | Phone and email validation |
| **datetime** | Timestamp handling |
| **unittest** | Automated testing |
| **os** | File system operations |
| **PEP-8** | Code style and formatting |

---

## 🖥️ Sample Output

```
========================================
         CONTACT MANAGEMENT SYSTEM
========================================

   1. Add New Contact
   2. Search Contact
   3. Update Contact
   4. Delete Contact
   5. Display All Contacts
   6. Export Contacts to CSV
   7. Contact Statistics
   8. Exit

--------------------------------------------------
Enter your choice (1-8): 1

==================================================
                      ADD NEW CONTACT
==================================================

Enter Name: Sagar
Enter Phone (10-15 digits): 9876543210
Enter Email (optional): sagar@gmail.com
Enter Address (optional): Vizianagaram

Available Groups: Friends, Family, Work, Other
Enter Group (default: Other): Friends

[SUCCESS] Contact 'Sagar' added successfully!
```

---

## 🔮 Future Enhancements

- [ ] **GUI Interface** — Build a graphical interface using Tkinter or PyQt
- [ ] **Database Support** — Integrate SQLite or MySQL for scalable storage
- [ ] **Cloud Sync** — Sync contacts across devices using cloud APIs
- [ ] **Import Contacts** — Import contacts from vCard, CSV, or other formats
- [ ] **Search Filters** — Search by group, email domain, or date range
- [ ] **Favorites** — Mark contacts as favorites for quick access
- [ ] **Pagination** — Paginate large contact lists for better performance
- [ ] **Multi-language** — Support for multiple languages

---

## 👤 Author

**Sagar**  
*Python Intern — The Developers Arena*  

- 📧 Email: sagar@example.com
- 💼 LinkedIn: [linkedin.com/in/sagar](https://linkedin.com/in/sagar)
- 🐙 GitHub: [github.com/sagar](https://github.com/sagar)

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgements

- **The Developers Arena** — For providing this internship opportunity
- **Python Community** — For extensive documentation and resources
- **Open Source Contributors** — For making learning accessible

---

<p align="center">
  Made with ❤️ by Sagar<br>
  © 2026 — The Developers Arena Python Internship — Week 3
</p>

