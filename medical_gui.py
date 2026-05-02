#!/usr/bin/env python3
"""
Medical Lab System — GUI Interface (Tkinter)
Reads/writes the same data files as the C program.
"""
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import csv
import os
import datetime
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
# ═══════════════════════════════════════════════
#  Data Helpers
# ═══════════════════════════════════════════════
def read_csv(filename):
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return [row for row in csv.reader(f)]
def write_csv(filename, rows):
    path = os.path.join(DATA_DIR, filename)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerows(rows)
def get_next_id(filename):
    rows = read_csv(filename)
    if not rows:
        return 1
    ids = [int(r[0]) for r in rows if r]
    return max(ids) + 1 if ids else 1
def find_user(username, password):
    for row in read_csv("users.txt"):
        if len(row) >= 5 and row[1] == username and row[2] == password and row[4] == "1":
            return {
                "id": int(row[0]), "name": row[1],
                "role": int(row[3]), "role_name": ["Patient", "Technician", "Admin"][int(row[3])]
            }
    return None
def find_patient_by_user(user_id):
    for row in read_csv("patients.txt"):
        if len(row) >= 7 and row[5] == str(user_id) and row[6] == "1":
            return {
                "id": int(row[0]), "name": row[1],
                "age": row[2], "gender": row[3], "contact": row[4]
            }
    return None
def find_test_by_id(tid):
    for row in read_csv("lab_tests.txt"):
        if len(row) >= 7 and row[0] == str(tid) and row[6] == "1":
            return row
    return None
def find_patient_by_id(pid):
    for row in read_csv("patients.txt"):
        if len(row) >= 7 and row[0] == str(pid) and row[6] == "1":
            return row
    return None
# ═══════════════════════════════════════════════
#  Main Application
# ═══════════════════════════════════════════════
class MedicalLabApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Medical Lab System")
        self.root.geometry("900x650")
        self.root.minsize(700, 500)
        # Color scheme
        self.bg = "#0f1923"
        self.fg = "#e0e0e0"
        self.accent = "#00bcd4"
        self.success = "#4caf50"
        self.warn = "#ff9800"
        self.danger = "#f44336"
        self.card_bg = "#1a2a38"
        self.input_bg = "#243447"
        self.root.configure(bg=self.bg)
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.current_user = None
        self.current_patient = None
        self.main_frame = tk.Frame(self.root, bg=self.bg)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        self.show_login()
    # ─── UI Helpers ─────────────────────────────────
    def clear(self):
        for w in self.main_frame.winfo_children():
            w.destroy()
    def header(self, text, subtext=None):
        h = tk.Frame(self.main_frame, bg=self.bg)
        h.pack(fill=tk.X, pady=(15, 5))
        tk.Label(h, text=text, font=("Segoe UI", 20, "bold"),
                 bg=self.bg, fg=self.accent).pack()
        if subtext:
            tk.Label(h, text=subtext, font=("Segoe UI", 9),
                     bg=self.bg, fg="#8899aa").pack()
        tk.Frame(self.main_frame, height=2, bg=self.accent).pack(fill=tk.X, padx=40, pady=(0, 15))
    def card(self, parent, text, command=None, color=None):
        c = tk.Frame(parent, bg=self.card_bg, relief=tk.RIDGE, bd=1, padx=15, pady=12)
        c.pack(fill=tk.X, pady=4, padx=10)
        lbl = tk.Label(c, text=text, font=("Segoe UI", 11),
                       bg=self.card_bg, fg=color or self.fg, anchor="w")
        lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)
        if command:
            btn = tk.Button(c, text="▶", font=("Segoe UI", 10, "bold"),
                            bg=self.accent, fg="white", bd=0, padx=12, pady=2,
                            activebackground="#0097a7", cursor="hand2", command=command)
            btn.pack(side=tk.RIGHT)
        return c
    def labeled_entry(self, parent, label, default="", width=40):
        f = tk.Frame(parent, bg=self.bg)
        f.pack(fill=tk.X, pady=3)
        tk.Label(f, text=label, font=("Segoe UI", 10),
                 bg=self.bg, fg=self.fg, width=18, anchor="w").pack(side=tk.LEFT)
        e = tk.Entry(f, font=("Segoe UI", 10), bg=self.input_bg, fg=self.fg,
                     insertbackground=self.fg, relief=tk.FLAT, bd=0, width=width)
        e.insert(0, default)
        e.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=4)
        return e
    def treeview(self, parent, columns, headings, data):
        f = tk.Frame(parent, bg=self.bg)
        f.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        tree = ttk.Treeview(f, columns=columns, show="headings",
                            selectmode="browse", height=12)
        vsb = ttk.Scrollbar(f, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=vsb.set)
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        style = ttk.Style()
        style.configure("Treeview", background=self.card_bg, foreground=self.fg,
                        fieldbackground=self.card_bg, rowheight=28)
        style.configure("Treeview.Heading", background=self.input_bg, foreground=self.accent)
        for col, head in zip(columns, headings):
            tree.heading(col, text=head)
            tree.column(col, anchor="center", width=120)
        for row in data:
            tags = ()
            tree.insert("", tk.END, values=row, tags=tags)
        return tree
    def btn(self, parent, text, command, color=None, bg_color=None):
        return tk.Button(parent, text=text, font=("Segoe UI", 10),
                         bg=bg_color or self.accent, fg="white", bd=0,
                         padx=20, pady=6, cursor="hand2",
                         activebackground="#0097a7", command=command)
    # ─── Login Screen ───────────────────────────────
    def show_login(self):
        self.clear()
        self.root.geometry("500x480")
        tk.Frame(self.main_frame, bg=self.bg, height=60).pack()
        self.header("Medical Lab System", "v1.0 — C Structured Programming Project")
        card = tk.Frame(self.main_frame, bg=self.card_bg, padx=40, pady=25,
                        relief=tk.RIDGE, bd=1)
        card.pack(pady=20)
        tk.Label(card, text="Sign In", font=("Segoe UI", 16, "bold"),
                 bg=self.card_bg, fg=self.accent).pack(pady=(0, 15))
        self.login_user_e = self.labeled_entry(card, "Username:", "", 30)
        self.login_pass_e = self.labeled_entry(card, "Password:", "", 30)
        self.login_pass_e.configure(show="*")
        btn_f = tk.Frame(card, bg=self.card_bg)
        btn_f.pack(fill=tk.X, pady=(15, 5))
        self.btn(btn_f, "  Login  ", self.do_login).pack(side=tk.LEFT, padx=5)
        self.btn(btn_f, "  Sign Up  ", self.show_signup,
                 bg_color="#455a64").pack(side=tk.LEFT, padx=5)
        # Quick login buttons
        tk.Label(self.main_frame, text="Quick Login (Demo):",
                 font=("Segoe UI", 9), bg=self.bg, fg="#667788").pack()
        qf = tk.Frame(self.main_frame, bg=self.bg)
        qf.pack(pady=5)
        demos = [("Alice (Patient)", "alice", "pass123"),
                 ("Bob (Patient)", "bob", "pass123"),
                 ("Tech1", "tech1", "lab456"),
                 ("Admin", "admin1", "admin99")]
        for label, u, p in demos:
            tk.Button(qf, text=label, font=("Segoe UI", 8),
                      bg="#1a2a38", fg=self.fg, bd=1, padx=8, pady=2,
                      command=lambda u=u, p=p: self.fast_login(u, p)).pack(side=tk.LEFT, padx=3)
    def fast_login(self, username, password):
        self.login_user_e.delete(0, tk.END)
        self.login_user_e.insert(0, username)
        self.login_pass_e.delete(0, tk.END)
        self.login_pass_e.insert(0, password)
        self.do_login()
    def do_login(self):
        u = self.login_user_e.get()
        p = self.login_pass_e.get()
        if not u or not p:
            messagebox.showwarning("Login", "Enter username and password.")
            return
        user = find_user(u, p)
        if not user:
            messagebox.showerror("Login", "Invalid credentials.")
            return
        self.current_user = user
        self.current_patient = find_patient_by_user(user["id"])
        self.root.geometry("900x650")
        if user["role"] == 0:
            self.show_patient_dashboard()
        elif user["role"] == 1:
            self.show_technician_dashboard()
        else:
            self.show_admin_dashboard()
    # ─── Sign Up ────────────────────────────────────
    def show_signup(self):
        self.clear()
        self.root.geometry("500x600")
        self.header("Create Account")
        card = tk.Frame(self.main_frame, bg=self.card_bg, padx=40, pady=25,
                        relief=tk.RIDGE, bd=1)
        card.pack(pady=10)
        self.su_user_e = self.labeled_entry(card, "Username:", "", 30)
        self.su_pass_e = self.labeled_entry(card, "Password:", "", 30)
        self.su_pass_e.configure(show="*")
        tk.Label(card, text="Role:", font=("Segoe UI", 10),
                 bg=self.card_bg, fg=self.fg).pack(anchor="w", pady=(8, 2))
        self.su_role_var = tk.StringVar(value="Patient")
        rf = tk.Frame(card, bg=self.card_bg)
        rf.pack(fill=tk.X)
        for r in ["Patient", "Technician", "Admin"]:
            tk.Radiobutton(rf, text=r, variable=self.su_role_var, value=r,
                           bg=self.card_bg, fg=self.fg, selectcolor=self.card_bg,
                           activebackground=self.card_bg, font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=5)
        # Patient-specific fields
        self.su_profile_f = tk.LabelFrame(card, text="Patient Profile (optional)",
                                          bg=self.card_bg, fg="#8899aa",
                                          font=("Segoe UI", 9), padx=10, pady=8)
        self.su_name_e = self.labeled_entry(self.su_profile_f, "Full Name:", "", 25)
        self.su_age_e = self.labeled_entry(self.su_profile_f, "Age:", "", 25)
        self.su_contact_e = self.labeled_entry(self.su_profile_f, "Contact:", "", 25)
        self.su_profile_f.pack(fill=tk.X, pady=10)
        btn_f = tk.Frame(card, bg=self.card_bg)
        btn_f.pack(pady=10)
        self.btn(btn_f, "  Create Account  ", self.do_signup).pack(side=tk.LEFT, padx=5)
        self.btn(btn_f, "  Back  ", self.show_login,
                 bg_color="#455a64").pack(side=tk.LEFT, padx=5)
    def do_signup(self):
        u = self.su_user_e.get().strip()
        p = self.su_pass_e.get().strip()
        if not u or not p:
            messagebox.showwarning("Sign Up", "Username and password required.")
            return
        # Check duplicate
        for row in read_csv("users.txt"):
            if row[1] == u and row[4] == "1":
                messagebox.showerror("Sign Up", "Username already taken.")
                return
        role_map = {"Patient": 0, "Technician": 1, "Admin": 2}
        role = role_map[self.su_role_var.get()]
        users = read_csv("users.txt")
        uid = get_next_id("users.txt")
        users.append([uid, u, p, role, 1])
        write_csv("users.txt", users)
        # Create patient profile if applicable
        if role == 0:
            name = self.su_name_e.get().strip() or u
            age = self.su_age_e.get().strip() or "25"
            contact = self.su_contact_e.get().strip() or "none"
            patients = read_csv("patients.txt")
            pid = get_next_id("patients.txt")
            patients.append([pid, name, age, "M", contact, uid, 1])
            write_csv("patients.txt", patients)
        messagebox.showinfo("Success", f"Account '{u}' created! You can now log in.")
        self.show_login()
    # ─── Sidebar ────────────────────────────────────
    def nav_item(self, parent, text, command, is_logout=False):
        """A sleek sidebar navigation button."""
        bg = self.card_bg
        fg = "#ff6b6b" if is_logout else self.fg
        hover = "#1e3345" if not is_logout else "#2a1a22"
        f = tk.Frame(parent, bg=bg, cursor="hand2")
        f.pack(fill=tk.X, padx=8, pady=2)
        # Accent bar (hidden by default)
        bar = tk.Frame(f, bg=bg, width=3)
        bar.pack(side=tk.LEFT, fill=tk.Y)
        lbl = tk.Label(f, text=text, font=("Segoe UI", 10),
                       bg=bg, fg=fg, anchor="w", padx=12, pady=8)
        lbl.pack(side=tk.LEFT, fill=tk.X, expand=True)
        def on_enter(e):
            f.configure(bg=hover)
            lbl.configure(bg=hover)
            bar.configure(bg="#00838f" if not is_logout else "#c62828")
        def on_leave(e):
            f.configure(bg=bg)
            lbl.configure(bg=bg)
            bar.configure(bg=bg)
        def on_click(e):
            command()
        for w in (f, lbl):
            w.bind("<Enter>", on_enter)
            w.bind("<Leave>", on_leave)
            w.bind("<Button-1>", on_click)
        return f
    def sidebar(self, parent, title, role_label, items, logout_cmd):
        """Creates a refined sidebar + content layout."""
        self.clear()
        self.root.geometry("950x650")
        outer = tk.Frame(parent, bg=self.bg)
        outer.pack(fill=tk.BOTH, expand=True)
        # ── Sidebar ──
        side = tk.Frame(outer, bg=self.card_bg, width=210)
        side.pack(fill=tk.Y, side=tk.LEFT)
        side.pack_propagate(False)
        # User header
        tk.Label(side, text=title, font=("Segoe UI", 13, "bold"),
                 bg=self.card_bg, fg=self.accent).pack(pady=(22, 2))
        # Role badge
        badge = tk.Frame(side, bg="#003544", padx=10, pady=2)
        badge.pack(pady=(0, 18))
        tk.Label(badge, text=role_label, font=("Segoe UI", 8),
                 bg="#003544", fg=self.accent).pack()
        # Separator
        tk.Frame(side, height=1, bg="#2a3a48").pack(fill=tk.X, padx=14, pady=(0, 12))
        # Nav items with icons
        icon_map = {
            "Edit Profile": "👤",
            "View Test Results": "📋",
            "View Abnormal Results": "⚠️",
            "View Pending Requests": "📥",
            "Enter Test Result": "✏️",
            "Add Lab Test": "➕",
            "List All Tests": "🔬",
            "Create Request": "📄",
            "View Reports": "📊",
        }
        for label, cmd in items:
            icon = icon_map.get(label, "•")
            self.nav_item(side, f"{icon}  {label}", cmd)
        # Push logout to bottom
        tk.Frame(side, bg=self.card_bg, height=0).pack(fill=tk.BOTH, expand=True)
        # Separator before logout
        tk.Frame(side, height=1, bg="#2a3a48").pack(fill=tk.X, padx=14, pady=(0, 8))
        self.nav_item(side, "🚪  Logout", logout_cmd, is_logout=True)
        tk.Frame(side, bg=self.card_bg, height=12).pack()
        # ── Content area ──
        # Subtle accent top bar
        top_bar = tk.Frame(outer, bg=self.accent, height=3)
        top_bar.pack(fill=tk.X, side=tk.TOP)
        self.content_frame = tk.Frame(outer, bg=self.bg)
        self.content_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        return self.content_frame
    # ─── Patient Dashboard ───────────────────────────
    def show_patient_dashboard(self):
        items = [
            ("Edit Profile", self.patient_edit),
            ("View Test Results", self.patient_view_results),
            ("View Abnormal Results", self.patient_view_abnormal),
        ]
        name = self.current_patient["name"] if self.current_patient else self.current_user["name"]
        self.sidebar(self.main_frame, f"Hi, {name}", "Patient", items, self.show_login)
        # Default view
        self.patient_view_results()
    def patient_edit(self):
        for w in self.content_frame.winfo_children():
            w.destroy()
        f = tk.Frame(self.content_frame, bg=self.bg)
        f.pack(pady=10)
        if not self.current_patient:
            tk.Label(f, text="No patient profile linked.", font=("Segoe UI", 12),
                     bg=self.bg, fg=self.danger).pack()
            return
        p = self.current_patient
        name_e = self.labeled_entry(f, "Name:", p["name"])
        age_e = self.labeled_entry(f, "Age:", str(p["age"]))
        contact_e = self.labeled_entry(f, "Contact:", p["contact"])
        def save():
            name = name_e.get().strip()
            age = age_e.get().strip()
            contact = contact_e.get().strip()
            if not name or not age:
                messagebox.showwarning("Edit", "Name and age required.")
                return
            patients = read_csv("patients.txt")
            for idx, row in enumerate(patients):
                if row[0] == str(p["id"]):
                    patients[idx] = [str(p["id"]), name, age, p["gender"], contact,
                                     str(self.current_user["id"]), "1"]
                    break
            write_csv("patients.txt", patients)
            self.current_patient = find_patient_by_user(self.current_user["id"])
            messagebox.showinfo("Success", "Profile updated!")
            self.patient_edit()
        self.btn(f, "  Save  ", save).pack(pady=15)
    def patient_view_results(self):
        for w in self.content_frame.winfo_children():
            w.destroy()
 
        if not self.current_patient:
            tk.Label(self.content_frame, text="No patient profile linked.",
                     font=("Segoe UI", 12), bg=self.bg, fg=self.danger).pack()
            return
        pid = self.current_patient["id"]
        results = read_csv("test_results.txt")
        tests = read_csv("lab_tests.txt")
        data = []
        for r in results:
            if r[1] == str(pid) and r[7] == "1":
                t = find_test_by_id(int(r[2]))
                tname = t[1] if t else "Unknown"
                status = "⚠ ABNORMAL" if r[6] == "1" else "✓ Normal"
                data.append((r[0], tname, r[3], r[4], status))
        if not data:
            tk.Label(self.content_frame, text="No test results yet.",
                     font=("Segoe UI", 12), bg=self.bg, fg="#667788").pack(pady=30)
            return
        columns = ("id", "test", "value", "date", "status")
        headings = ("ID", "Test Name", "Value", "Date", "Status")
        self.treeview(self.content_frame, columns, headings, data)
    def patient_view_abnormal(self):
        for w in self.content_frame.winfo_children():
            w.destroy()
 
        if not self.current_patient:
            tk.Label(self.content_frame, text="No patient profile linked.",
                     font=("Segoe UI", 12), bg=self.bg, fg=self.danger).pack()
            return
        pid = self.current_patient["id"]
        results = read_csv("test_results.txt")
        tests = read_csv("lab_tests.txt")
        data = []
        for r in results:
            if r[1] == str(pid) and r[6] == "1" and r[7] == "1":
                t = find_test_by_id(int(r[2]))
                tname = t[1] if t else "Unknown"
                normal_range = f"{t[3]}-{t[4]} {t[5]}" if t else "?"
                data.append((r[0], tname, r[3], normal_range))
        if not data:
            tk.Label(self.content_frame, text="✅ No abnormal results found — you're healthy!",
                     font=("Segoe UI", 14), bg=self.bg, fg=self.success).pack(pady=40)
            return
        columns = ("id", "test", "value", "range")
        headings = ("ID", "Test Name", "Your Value", "Normal Range")
        self.treeview(self.content_frame, columns, headings, data)
    # ─── Technician Dashboard ────────────────────────
    def show_technician_dashboard(self):
        items = [
            ("View Pending Requests", self.tech_pending),
            ("Enter Test Result", self.tech_enter_result),
        ]
        self.sidebar(self.main_frame, f"Tech: {self.current_user['name']}",
                     "Lab Technician", items, self.show_login)
        self.tech_pending()
    def get_pending_data(self):
        requests = read_csv("requests.txt")
        data = []
        for rq in requests:
            if len(rq) >= 7 and rq[4] == "pending" and rq[6] == "1":
                p = find_patient_by_id(int(rq[1]))
                pname = p[1] if p else "Unknown"
                t = find_test_by_id(int(rq[2]))
                tname = t[1] if t else "Unknown"
                data.append((rq[0], pname, tname, rq[3]))
        return data
    def tech_pending(self):
        for w in self.content_frame.winfo_children():
            w.destroy()
        data = self.get_pending_data()
        if not data:
            tk.Label(self.content_frame, text="No pending requests.",
                     font=("Segoe UI", 12), bg=self.bg, fg="#667788").pack(pady=30)
            return
        columns = ("req_id", "patient", "test", "date")
        headings = ("Req ID", "Patient", "Test", "Date")
        self.treeview(self.content_frame, columns, headings, data)
        # Refresh button
        self.btn(self.content_frame, "⟳ Refresh", self.tech_pending,
                 bg_color="#455a64").pack(pady=8)
    def tech_enter_result(self):
        for w in self.content_frame.winfo_children():
            w.destroy()
        data = self.get_pending_data()
        if not data:
            tk.Label(self.content_frame, text="No pending requests to process.",
                     font=("Segoe UI", 12), bg=self.bg, fg="#667788").pack(pady=30)
            return
        columns = ("req_id", "patient", "test", "date")
        headings = ("Req ID", "Patient", "Test", "Date")
        tree = self.treeview(self.content_frame, columns, headings, data)
        f = tk.Frame(self.content_frame, bg=self.bg)
        f.pack(pady=10)
        tk.Label(f, text="Request ID:", font=("Segoe UI", 10),
                 bg=self.bg, fg=self.fg).pack(side=tk.LEFT, padx=5)
        req_e = tk.Entry(f, font=("Segoe UI", 10), bg=self.input_bg, fg=self.fg,
                         insertbackground=self.fg, relief=tk.FLAT, bd=0, width=10)
        req_e.pack(side=tk.LEFT, ipady=4)
        tk.Label(f, text="Value:", font=("Segoe UI", 10),
                 bg=self.bg, fg=self.fg).pack(side=tk.LEFT, padx=5)
        val_e = tk.Entry(f, font=("Segoe UI", 10), bg=self.input_bg, fg=self.fg,
                         insertbackground=self.fg, relief=tk.FLAT, bd=0, width=10)
        val_e.pack(side=tk.LEFT, ipady=4)
        def submit():
            req_str = req_e.get().strip()
            val_str = val_e.get().strip()
            if not req_str or not val_str:
                messagebox.showwarning("Result", "Enter both Request ID and Value.")
                return
            try:
                req_id = int(req_str)
                val = float(val_str)
            except ValueError:
                messagebox.showerror("Error", "Invalid input.")
                return
            requests = read_csv("requests.txt")
            target = None
            for idx, rq in enumerate(requests):
                if rq[0] == str(req_id) and rq[4] == "pending" and rq[6] == "1":
                    target = idx
                    break
            if target is None:
                messagebox.showerror("Error", "Request not found or already completed.")
                return
            rq = requests[target]
            tid = int(rq[2])
            t = find_test_by_id(tid)
            if not t:
                messagebox.showerror("Error", "Test not found in database.")
                return
            normal_min, normal_max = float(t[3]), float(t[4])
            is_abnormal = 1 if (val < normal_min or val > normal_max) else 0
            # Add test result
            results = read_csv("test_results.txt")
            rid = get_next_id("test_results.txt")
            today = datetime.date.today().isoformat()
            results.append([rid, rq[1], tid, f"{val:.2f}", today,
                            str(self.current_user["id"]), is_abnormal, 1])
            write_csv("test_results.txt", results)
            # Mark request completed
            requests[target][4] = "completed"
            write_csv("requests.txt", requests)
            status = "⚠ ABNORMAL" if is_abnormal else "✓ Normal"
            messagebox.showinfo("Result Entered",
                                f"Result for Request #{req_id}: {val} ({status})")
            self.tech_enter_result()
        self.btn(f, "  Submit Result  ", submit).pack(side=tk.LEFT, padx=10)
    # ─── Admin Dashboard ─────────────────────────────
    def show_admin_dashboard(self):
        items = [
            ("Add Lab Test", self.admin_add_test),
            ("List All Tests", self.admin_list_tests),
            ("Create Request", self.admin_create_request),
            ("View Reports", self.admin_view_reports),
        ]
        self.sidebar(self.main_frame, f"Admin: {self.current_user['name']}",
                     "Administrator", items, self.show_login)
        self.admin_view_reports()
    def admin_add_test(self):
        for w in self.content_frame.winfo_children():
            w.destroy()
        f = tk.Frame(self.content_frame, bg=self.bg)
        f.pack(pady=10)
        name_e = self.labeled_entry(f, "Test Name:", "", 35)
        cat_e = self.labeled_entry(f, "Category:", "Blood", 35)
        min_e = self.labeled_entry(f, "Normal Min:", "0", 20)
        max_e = self.labeled_entry(f, "Normal Max:", "100", 20)
        unit_e = self.labeled_entry(f, "Unit:", "mg/dL", 20)
        def submit():
            name = name_e.get().strip()
            cat = cat_e.get().strip()
            if not name or not cat:
                messagebox.showwarning("Add Test", "Name and category required.")
                return
            try:
                nmin = float(min_e.get())
                nmax = float(max_e.get())
            except ValueError:
                messagebox.showerror("Error", "Invalid range values.")
                return
            if nmax <= nmin:
                messagebox.showerror("Error", "Max must be greater than min.")
                return
            unit = unit_e.get().strip()
            tests = read_csv("lab_tests.txt")
            tid = get_next_id("lab_tests.txt")
            tests.append([tid, name, cat, f"{nmin:.2f}", f"{nmax:.2f}", unit, 1])
            write_csv("lab_tests.txt", tests)
            messagebox.showinfo("Success", f"Test '{name}' added (ID: {tid}).")
            self.admin_add_test()
        self.btn(f, "  Add Test  ", submit).pack(pady=12)
    def admin_list_tests(self):
        for w in self.content_frame.winfo_children():
            w.destroy()
        tests = read_csv("lab_tests.txt")
        data = []
        for t in tests:
            if len(t) >= 7 and t[6] == "1":
                data.append((t[0], t[1], t[2], f"{t[3]} - {t[4]}", t[5]))
        columns = ("id", "name", "cat", "range", "unit")
        headings = ("ID", "Test Name", "Category", "Normal Range", "Unit")
        self.treeview(self.content_frame, columns, headings, data)
        self.btn(self.content_frame, "⟳ Refresh", self.admin_list_tests,
                 bg_color="#455a64").pack(pady=8)
    def admin_create_request(self):
        for w in self.content_frame.winfo_children():
            w.destroy()
        # Patients list
        patients = read_csv("patients.txt")
        pat_data = [(p[0], p[1], p[2], p[3]) for p in patients if p[6] == "1"]
        tk.Label(self.content_frame, text="Patients:", font=("Segoe UI", 10, "bold"),
                 bg=self.bg, fg=self.fg).pack(anchor="w", padx=10)
        self.treeview(self.content_frame, ("id", "name", "age", "gender"),
                      ("ID", "Name", "Age", "Gender"), pat_data)
        # Tests list
        tests = read_csv("lab_tests.txt")
        test_data = [(t[0], t[1], t[2], f"{t[3]}-{t[4]} {t[5]}") for t in tests if t[6] == "1"]
        tk.Label(self.content_frame, text="Available Tests:", font=("Segoe UI", 10, "bold"),
                 bg=self.bg, fg=self.fg).pack(anchor="w", padx=10, pady=(10, 0))
        self.treeview(self.content_frame, ("id", "name", "cat", "range"),
                      ("ID", "Name", "Category", "Range"), test_data)
        f = tk.Frame(self.content_frame, bg=self.bg)
        f.pack(pady=10)
        tk.Label(f, text="Patient ID:", font=("Segoe UI", 10),
                 bg=self.bg, fg=self.fg).pack(side=tk.LEFT, padx=5)
        pid_e = tk.Entry(f, font=("Segoe UI", 10), bg=self.input_bg, fg=self.fg,
                         insertbackground=self.fg, relief=tk.FLAT, bd=0, width=8)
        pid_e.pack(side=tk.LEFT, ipady=4)
        tk.Label(f, text="Test ID:", font=("Segoe UI", 10),
                 bg=self.bg, fg=self.fg).pack(side=tk.LEFT, padx=5)
        tid_e = tk.Entry(f, font=("Segoe UI", 10), bg=self.input_bg, fg=self.fg,
                         insertbackground=self.fg, relief=tk.FLAT, bd=0, width=8)
        tid_e.pack(side=tk.LEFT, ipady=4)
        def submit():
            try:
                pid = int(pid_e.get().strip())
                tid = int(tid_e.get().strip())
            except ValueError:
                messagebox.showerror("Error", "Invalid IDs.")
                return
            # Validate references
            p = find_patient_by_id(pid)
            t = find_test_by_id(tid)
            if not p or not t:
                messagebox.showerror("Error", "Patient or Test not found.")
                return
            requests = read_csv("requests.txt")
            rid = get_next_id("requests.txt")
            today = datetime.date.today().isoformat()
            requests.append([rid, pid, tid, today, "pending",
                             str(self.current_user["id"]), 1])
            write_csv("requests.txt", requests)
            messagebox.showinfo("Success", f"Request #{rid} created for {p[1]} → {t[1]}.")
            self.admin_create_request()
        self.btn(f, "  Create Request  ", submit).pack(pady=10)
    def admin_view_reports(self):
        for w in self.content_frame.winfo_children():
            w.destroy()
        patients = read_csv("patients.txt")
        results = read_csv("test_results.txt")
        requests = read_csv("requests.txt")
        tests = read_csv("lab_tests.txt")
        active_patients = sum(1 for p in patients if len(p) >= 7 and p[6] == "1")
        total_results = sum(1 for r in results if len(r) >= 8 and r[7] == "1")
        abnormal = sum(1 for r in results if len(r) >= 8 and r[6] == "1" and r[7] == "1")
        pending_req = sum(1 for r in requests if len(r) >= 7 and r[4] == "pending" and r[6] == "1")
        completed_req = sum(1 for r in requests if len(r) >= 7 and r[4] == "completed" and r[6] == "1")
        stats = [
            ("Active Patients", active_patients),
            ("Lab Tests on File", len(tests)),
            ("Total Results", total_results),
            ("Abnormal Results", f"{abnormal} ({abnormal/total_results*100:.1f}%)" if total_results else "0"),
            ("Pending Requests", pending_req),
            ("Completed Requests", completed_req),
        ]
        sf = tk.Frame(self.content_frame, bg=self.card_bg, padx=15, pady=10, relief=tk.RIDGE, bd=1)
        sf.pack(fill=tk.X, padx=10, pady=5)
        for label, val in stats:
            rf = tk.Frame(sf, bg=self.card_bg)
            rf.pack(fill=tk.X, pady=2)
            tk.Label(rf, text=label, font=("Segoe UI", 10),
                     bg=self.card_bg, fg="#8899aa", width=22, anchor="w").pack(side=tk.LEFT)
            tk.Label(rf, text=str(val), font=("Segoe UI", 11, "bold"),
                     bg=self.card_bg, fg=self.accent, anchor="w").pack(side=tk.LEFT)
        self.btn(self.content_frame, "⟳ Refresh", self.admin_view_reports,
                 bg_color="#455a64").pack(pady=8)
# ═══════════════════════════════════════════════
#  Entry Point
# ═══════════════════════════════════════════════
if __name__ == "__main__":
    root = tk.Tk()
    app = MedicalLabApp(root)
    root.mainloop()
