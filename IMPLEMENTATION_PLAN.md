# Medical Lab System — Implementation Plan

**Goal:** A structured programming project in C with login/signup, patient/technician/admin roles, text file persistence, and a Tkinter GUI bonus layer.

## Architecture

### Data Files (shared between C and Python GUI)
- `data/patients.txt` — Patient records
- `data/users.txt` — Login credentials
- `data/lab_tests.txt` — Available lab tests with normal ranges
- `data/test_results.txt` — Individual test results
- `data/requests.txt` — Test requests (pending/completed)

### C Program (console)
- Structs with arrays (fixed-size, no dynamic allocation)
- Console menu system
- All CRUD operations

### Python GUI (bonus)
- Tkinter GUI that reads/writes same text files
- Communicates through shared file format

## File Structure
```
medical-system/
├── Makefile
├── src/
│   ├── main.c           — Entry point, menu dispatch
│   ├── structs.h        — All struct definitions, constants
│   ├── auth.h / auth.c  — Login / Signup
│   ├── fileio.h / fileio.c — Load/Save data
│   ├── patient.h / patient.c — Patient functions
│   ├── tech.h / tech.c — Lab technician functions
│   ├── admin.h / admin.c — Admin functions
│   └── menu.h / menu.c — Console menu rendering
├── data/                — Text file data store
└── medical_gui.py       — Python Tkinter GUI (bonus)
```
