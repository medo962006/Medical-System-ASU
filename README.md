# 🏥 Medical Lab System — Structured Programming Project

A complete **C structured programming project** for a medical laboratory management system with role-based authentication, patient management, lab test tracking, technician workflow, administrative reports, and a bonus **Python/Tkinter GUI**.

> **Course:** Structured Programming (C)  
> **University:** Ain Shams University (ASU)  
> **Language:** C (ISO C11) + Python 3 (Tkinter GUI)  
> **Persistence:** CSV-style text files

---

## 📋 Table of Contents

- [Features](#-features)
- [Architecture](#-architecture)
- [Data Model](#-data-model)
- [User Roles](#-user-roles)
- [Quick Start](#-quick-start)
- [Test Credentials](#-test-credentials)
- [Running the GUI](#-running-the-gui-bonus)
- [Test Suite](#-test-suite)
- [Key Design Decisions](#-key-design-decisions)
- [Building from Source](#-building-from-source)
- [Suggestions for Extension](#-suggestions-for-extension)

---

## ✨ Features

### Core (C Console)
- **🔐 Login & Sign Up** — multi-role authentication (Patient / Lab Technician / Admin)
- **👤 Patient Functions** — edit personal profile, view all test results, filter abnormal results
- **🔬 Lab Technician Functions** — view pending test requests, enter test results with auto-abnormal detection
- **⚙️ Admin Functions** — add new lab tests, create test requests for patients, view system-wide reports
- **💾 Text File Persistence** — all data saved to CSV files, loaded on startup, saved on every mutation
- **🖥️ Console UI** — box-drawn menus with clear visual hierarchy

### GUI Bonus (Python/Tkinter)
- **Modern dark-themed interface** shared with the same data files
- **Sidebar navigation** with hover-reactive icons and role badges
- **Full CRUD parity** — all C console features available in the GUI
- **Live data tables** using ttk.Treeview with sortable columns

---

## 🏗️ Architecture

```
Medical-System-ASU/
├── Makefile                   # Build automation
├── seed_data.py               # Test data generator (20 lab tests, 6 users)
├── test_harness.sh            # Automated integrity tests
├── medical_gui.py             # Python/Tkinter GUI (bonus layer)
├── README.md                  # This file
├── IMPLEMENTATION_PLAN.md     # Original design document
│
├── data/                      # Persistent text file storage
│   ├── users.txt              # Login credentials + roles
│   ├── patients.txt           # Patient demographic info
│   ├── lab_tests.txt          # 20 medical tests with normal ranges
│   ├── test_results.txt       # Individual test results
│   └── requests.txt           # Test requests (pending/completed)
│
└── src/                       # C source code
    ├── main.c                 # Entry point — menu router
    ├── structs.h              # 6 struct definitions + utilities
    ├── fileio.c               # Load/save all text files
    ├── auth.c                 # Login + signup logic
    ├── patient.c              # Patient role functions
    ├── tech.c                 # Lab technician functions
    └── admin.c                # Admin functions + reports
```

---

## 📊 Data Model

| Struct | Fields | File | Purpose |
|--------|--------|------|---------|
| **User** | `id, username, password, role, active` | `users.txt` | Authentication & role assignment |
| **Patient** | `id, name, age, gender, contact, user_id` | `patients.txt` | Patient demographic profile |
| **LabTest** | `id, name, category, normal_min, normal_max, unit` | `lab_tests.txt` | Medical test catalog with reference ranges |
| **TestResult** | `id, patient_id, test_id, value, date, tech_id, is_abnormal` | `test_results.txt` | Individual test results |
| **Request** | `id, patient_id, test_id, date, status, requested_by` | `requests.txt` | Test request workflow |

### Entity Relationships

```
User ──→ Patient    (1:1 — one user profile per patient)
LabTest ──→ TestResult  (1:N — one test can have many results)
Patient ──→ TestResult  (1:N — one patient can have many results)
Patient ──→ Request  (1:N — one patient can have many requests)
Admin ──→ Request   (1:N — admin creates requests)
Technician ──→ TestResult (1:N — tech enters results)
```

---

## 👥 User Roles

| Role | Capabilities |
|------|-------------|
| **Patient** | Edit personal profile, view all test results, filter abnormal results |
| **Lab Technician** | View pending test requests, enter test results (auto-flagged abnormal if out of range) |
| **Admin** | Add new lab tests to catalog, create test requests for patients, view system reports |

### Report Features (Admin)
- System-wide statistics (active patients, test counts, abnormal rates)
- Per-patient result summaries
- Most-requested test rankings

---

## 🚀 Quick Start

### Prerequisites
- **C compiler** (gcc, tested with GCC 15)
- **Python 3** (for seed data and GUI)
- **Make** (build tool)
- **Tkinter** (for GUI — `python3-tk` on Debian/Ubuntu)

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/medo962006/Medical-System-ASU.git
cd Medical-System-ASU

# 2. Seed test data (one-time)
python3 seed_data.py

# 3. Build the C program
make

# 4. Run the console version
make run
```

### Seed Data
The project ships with **pre-built test data** including:
- **6 users** (3 patients, 2 technicians, 1 admin)
- **3 patients** with full profiles
- **20 lab tests** with real medical normal ranges (CBC, HbA1c, cholesterol panel, liver enzymes, thyroid panel, etc.)
- **17 test results** with a mix of normal and abnormal values
- **11 test requests** (some pending, some completed)

---

## 🔑 Test Credentials

| Username | Password | Role | Profile |
|----------|----------|------|---------|
| `alice` | `pass123` | **Patient** | Mostly normal results |
| `bob` | `pass123` | **Patient** | Several abnormal results (high glucose, cholesterol, liver enzymes) |
| `charlie` | `pass123` | **Patient** | Low Vitamin D and B12 |
| `tech1` | `lab456` | **Technician** | Can enter results |
| `tech2` | `lab456` | **Technician** | Can enter results |
| `admin1` | `admin99` | **Admin** | Full system control |

---

## 🖥️ Running the GUI (Bonus)

```bash
python3 medical_gui.py
```

The GUI reads and writes the **same data files** as the C program — no import/export needed. Changes in either interface are immediately visible in the other.

### GUI Features
- Dark theme with cyan accent (`#00bcd4`)
- Sidebar navigation with hover effects and emoji icons
- Role-specific dashboards (Patient / Technician / Admin)
- Quick-login buttons for demo users
- Tree view tables with scrollable data

---

## 🧪 Test Suite

```bash
bash test_harness.sh
```

Validates:
- ✅ All 5 data files exist and are readable
- ✅ Record counts match expected values
- ✅ Foreign key integrity (patient IDs, test IDs, user IDs)
- ✅ CSV field counts per file
- ✅ Abnormal flag consistency (checks all 17 test results against their normal ranges)

---

## 🛠️ Key Design Decisions

### 1. Fixed-Size Arrays (No malloc)
Classic C structured programming with `#define MAX_USERS 100` etc. No dynamic memory allocation — bounds are checked before every insertion.

### 2. Struct Composition over Inheritance
- `User` owns authentication credentials (username, password, role)
- `Patient` owns profile data (name, age, gender, contact)
- Linked by `user_id` foreign key — clean separation of concerns

### 3. Auto-Abnormal Detection
When a technician enters a test result, the system automatically computes `is_abnormal`:
```c
res.is_abnormal = (value < normal_min || value > normal_max) ? 1 : 0;
```

### 4. Shared File Format
Both C and Python parse the same comma-separated text files:
- C uses `fscanf()` with exact field matching
- Python uses `csv.reader()` with equivalent parsing
- This enables the GUI to work as a drop-in layer over the C backend

### 5. Soft Deletes
Each record has an `active` flag (1 = active, 0 = deleted). Records are never physically removed — they're filtered out of queries. This preserves referential integrity.

### 6. Box-Drawn Console UI
The C terminal interface uses Unicode box-drawing characters (╔═╗║╚═╝) for clean, readable menus.

---

## 🔧 Building from Source

### Clean Build
```bash
make clean && make
```

### Available Make Targets
| Target | Command | Description |
|--------|---------|-------------|
| `all` | `make` | Build the C executable |
| `run` | `make run` | Build and run |
| `clean` | `make clean` | Remove build artifacts |
| `data` | `make data` | Re-seed test data |
| `test` | `make test` | Run test harness |

### Compiler Flags
- `-Wall -Wextra` — all warnings enabled
- `-std=c11` — ISO C11 standard
- `-g` — debug symbols included
- `_GNU_SOURCE` defined for `strcasecmp()` compatibility

---

## 💡 Suggestions for Extension

| Area | Idea | Difficulty |
|------|------|------------|
| **Security** | Password hashing (SHA-256 instead of plaintext) | Easy |
| **Persistence** | Replace text files with SQLite | Medium |
| **Export** | Generate PDF reports using a library | Medium |
| **Notifications** | Email/SMS alerts for abnormal results | Hard |
| **Web Interface** | Build a Flask/FastAPI web app with the same data model | Medium |
| **Pagination** | Add scrolling/filtering for large datasets | Easy |
| **Date Filtering** | Filter results and reports by date range | Easy |
| **Result Editing** | Allow technicians to correct entered values | Easy |
| **Ncurses TUI** | Upgrade console UI with interactive ncurses menus | Medium |
| **Analytics** | Chart abnormal trends over time | Medium |

---

## 📁 File Format Reference

### users.txt
```
id,username,password,role,active
```
- role: 0=Patient, 1=Technician, 2=Admin

### patients.txt
```
id,name,age,gender,contact,user_id,active
```

### lab_tests.txt
```
id,name,category,normal_min,normal_max,unit,active
```

### test_results.txt
```
id,patient_id,test_id,value,date,technician_id,is_abnormal,active
```

### requests.txt
```
id,patient_id,test_id,date,status,requested_by,active
```
- status: "pending" or "completed"

---

## 📄 License

This project is created for educational purposes as part of the Structured Programming course at Ain Shams University.

---

*Built with C, Python, and ☕ — zero malloc, maximum learning.*
