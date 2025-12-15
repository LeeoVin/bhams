import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog
from datetime import date, datetime
import mysql.connector
import calendar
from decimal import Decimal, InvalidOperation, getcontext
import os
import sys
import shutil
from PIL import Image

getcontext().prec = 10

# UI COLORS
WINDOW_BG = "#e8f2f2"
FONT_COLOR = "#2b4f53"
WARNING_COLOR = "#ff4d4d"
TABLE_BG = "#ffffff"
HEADER_COLOR = "#6bb8b3"
FONT_MAIN = ("Segoe UI", 14)
FONT_HEADING = ("Segoe UI", 12, "bold")
BUTTON_COLOR = "#DA2864"

DB_CONFIG = {
    "host": "localhost",
    "user": "bhuser",
    "password": "yourpassword", 
    "database": "boarding_db"
}

if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads', 'ids')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# --- DATABASE HELPERS ---
def get_db(): 
    return mysql.connector.connect(**DB_CONFIG, use_pure=True)

def fetchall(query, params=None):
    conn = get_db(); cur = conn.cursor(dictionary=True)
    cur.execute(query, params or ()); rows = cur.fetchall()
    cur.close(); conn.close(); return rows

def fetchone(query, params=None):
    conn = get_db(); cur = conn.cursor(dictionary=True)
    cur.execute(query, params or ()); row = cur.fetchone()
    cur.close(); conn.close(); return row

def execute(query, params=None):
    conn = get_db(); cur = conn.cursor()
    try:
        cur.execute(query, params or ()); conn.commit()
        return cur.lastrowid
    except mysql.connector.Error as err:
        conn.rollback(); raise err
    finally: cur.close(); conn.close()

# --- LOGIC HELPERS ---
def to_decimal(x):
    if x is None: return Decimal("0")
    try: return Decimal(str(x))
    except (InvalidOperation, ValueError): return Decimal("0")

def months_between(a: date, b: date) -> int:
    if b < a: return 0
    months = (b.year - a.year) * 12 + (b.month - a.month)
    if b.day >= a.day: months += 1
    return max(0, months)

def calculate_balance_and_status(move_in: date, monthly_rent, deposit, payments_total):
    deposit, monthly_rent, payments_total = to_decimal(deposit), to_decimal(monthly_rent), to_decimal(payments_total)
    today = date.today()
    if monthly_rent <= 0 or today < move_in: return Decimal("0.00"), "Renting"
    months_elapsed = months_between(move_in, today)
    total_rent_due = monthly_rent * Decimal(months_elapsed)
    total_received = deposit + payments_total
    balance = total_rent_due - total_received 
    effective_paid_months = int(total_received // monthly_rent) if total_received > 0 else 0
    status = "Warning" if (months_elapsed - effective_paid_months) >= 3 else "Renting"
    return balance.quantize(Decimal("0.01")), status

def recompute_tenant(tid):
    t = fetchone("SELECT move_in, deposit, monthly_rent FROM tenants WHERE tenant_id=%s", (tid,))
    if not t: return Decimal("0.00")
    paid_row = fetchone("SELECT SUM(p.amount) AS total FROM payment_history ph JOIN payments p ON ph.payment_id = p.payment_id WHERE ph.tenant_id = %s", (tid,))
    balance, status = calculate_balance_and_status(t["move_in"] or date.today(), t["monthly_rent"] or 0, t["deposit"] or 0, paid_row["total"] or 0)
    execute("UPDATE tenants SET balance=%s, tenant_status=%s WHERE tenant_id=%s", (str(balance), status, tid))
    return balance

def update_all_tenants():
    rows = fetchall("SELECT tenant_id FROM tenants WHERE tenant_status != 'Archived'")
    for r in rows: recompute_tenant(r["tenant_id"])

def ensure_admin_exists():
    row = fetchone("SELECT COUNT(*) AS c FROM admin")
    if row["c"] == 0: execute("INSERT INTO admin (admin_name, admin_pass) VALUES (%s,%s)", ("Admin", "pass123"))

def is_valid_date(date_str):
    try:
        d = datetime.strptime(date_str, '%Y-%m-%d').date()
        if d.year > date.today().year:
            return False, "Invalid Date."
            
        return True, d
    except ValueError:
        return False, "Invalid format or non-existent date (Use YYYY-MM-DD)."
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

# --- UI CLASSES ---
class LoginWindow(ctk.CTk):
    def center_window(self, width, height):
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

    def __init__(self):
        super().__init__()
        self.title("Login")
        self.center_window(400, 350)
        self.configure(fg_color=WINDOW_BG)
        ensure_admin_exists()
        frm = ctk.CTkFrame(self, corner_radius=15, fg_color=WINDOW_BG)
        frm.pack(expand=True, fill="both", padx=40, pady=40)
        ctk.CTkLabel(frm, text="Agdao Boarding House", font=("Segoe UI", 20, "bold"), text_color=FONT_COLOR).pack(pady=30)
        self.user = ctk.CTkEntry(frm, placeholder_text="Username", height=35, fg_color="white")
        self.user.pack(fill="x", pady=5)
        self.passw = ctk.CTkEntry(frm, show="*", placeholder_text="Password", height=35, fg_color="white")
        self.passw.pack(fill="x", pady=5)
        ctk.CTkButton(frm, text="Login", fg_color=FONT_COLOR, command=self.login).pack(pady=30)

    def login(self):
        row = fetchone("SELECT admin_pass FROM admin WHERE admin_name=%s", (self.user.get(),))
        if row and row["admin_pass"] == self.passw.get():
            self.destroy()
            AdminDashboard().mainloop()
        else:
            messagebox.showerror("Error", "Invalid credentials.")

class AdminDashboard(ctk.CTk):
    def center_window(self, width, height, win=None):
        target = win if win else self
        x = (target.winfo_screenwidth() // 2) - (width // 2)
        y = (target.winfo_screenheight() // 2) - (height // 2)
        target.geometry(f"{width}x{height}+{x}+{y}")

    def __init__(self):
        super().__init__()
        self.title("Agdao Boarding House Management")
        self.center_window(1100, 750)
        self.configure(fg_color=WINDOW_BG)
        self.selected_tenant = None
        
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview.Heading", background=HEADER_COLOR, foreground="white", font=("Segoe UI", 11, "bold"))
        style.configure("Treeview", background="white", foreground="black", rowheight=25)
        style.map("Treeview", background=[('selected', FONT_COLOR)])
        
        update_all_tenants()
        self.create_widgets()

    def create_widgets(self):
        self.tabs = ctk.CTkTabview(self, fg_color=WINDOW_BG, segmented_button_selected_color=FONT_COLOR)
        self.tabs.pack(expand=True, fill="both", padx=20, pady=20)
        for t in ["Payment Overview", "Tenants", "Archive"]: self.tabs.add(t)
        self.build_dashboard()
        self.build_tenants_tab()
        self.build_archive_tab()
        self.logout_btn = ctk.CTkButton(self, text="Logout", width=100, fg_color=BUTTON_COLOR, command=self.logout)
        self.logout_btn.place(relx=1.0, rely=1.0, x=-20, y=-20, anchor="se")

    def logout(self):
        if messagebox.askyesno("Logout", "Are you sure?"):
            self.destroy()
            LoginWindow().mainloop()

    def build_dashboard(self):
        tab = self.tabs.tab("Payment Overview")
        self.yearly_label = ctk.CTkLabel(tab, text="Yearly: Php 0", font=FONT_MAIN, text_color=FONT_COLOR)
        self.yearly_label.pack(pady=5)
        self.monthly_label = ctk.CTkLabel(tab, text="Monthly: Php 0", font=FONT_MAIN, text_color=FONT_COLOR)
        self.monthly_label.pack(pady=5)
        cols = ("Month", "Total Payment")
        self.dashboard_tree = ttk.Treeview(tab, columns=cols, show="headings", height=12)
        for c in cols: 
            self.dashboard_tree.heading(c, text=c)
            self.dashboard_tree.column(c, anchor="center")
        self.dashboard_tree.pack(fill="x", padx=10, pady=10)
        ctk.CTkButton(tab, text="Refresh Overview", fg_color=FONT_COLOR, command=self.refresh_dashboard).pack(pady=10)
        self.refresh_dashboard()

    def refresh_dashboard(self):
        y = fetchone("SELECT SUM(amount) AS total FROM payments WHERE YEAR(payment_date)=YEAR(CURDATE())")
        m = fetchone("SELECT SUM(amount) AS total FROM payments WHERE YEAR(payment_date)=YEAR(CURDATE()) AND MONTH(payment_date)=MONTH(CURDATE())")
        self.yearly_label.configure(text=f"Yearly earnings ({date.today().year}): Php {to_decimal(y['total']):.2f}")
        self.monthly_label.configure(text=f"Monthly earnings: Php {to_decimal(m['total']):.2f}")
        for i in self.dashboard_tree.get_children(): self.dashboard_tree.delete(i)
        for month_num in range(1, 13):
            row = fetchone("SELECT SUM(amount) AS total FROM payments WHERE YEAR(payment_date)=%s AND MONTH(payment_date)=%s", (date.today().year, month_num))
            self.dashboard_tree.insert("", "end", values=(calendar.month_name[month_num], f"Php {to_decimal(row['total']):.2f}"))

    def build_tenants_tab(self):
        tab = self.tabs.tab("Tenants")
        left = ctk.CTkFrame(tab, fg_color=WINDOW_BG); left.pack(side="left", fill="y", padx=10)
        cols = ("Name", "Room", "Moved In", "Status")
        self.tenants_tree = ttk.Treeview(left, columns=cols, show="headings", height=20)
        for c in cols: 
            self.tenants_tree.heading(c, text=c)
            self.tenants_tree.column(c, width=120, anchor="center")
        self.tenants_tree.pack(pady=5); self.tenants_tree.bind("<<TreeviewSelect>>", self.select_tenant)
        self.tenants_tree.tag_configure("Warning", foreground=WARNING_COLOR, font=("Segoe UI", 10, "bold"))
        
        ctk.CTkButton(left, text="Add New Tenant", fg_color=FONT_COLOR, command=self.add_tenant_form).pack(fill="x", pady=2)
        ctk.CTkButton(left, text="Refresh List", fg_color=FONT_COLOR, command=self.load_tenants).pack(fill="x", pady=2)

        self.right = ctk.CTkFrame(tab, fg_color="white", corner_radius=15)
        self.right.pack(side="right", fill="both", expand=True, padx=10, pady=50)
        self.info_labels = {}
        for f in ["Name", "Contact", "Room", "Monthly Rent", "Balance", "ID Type"]:
            frame = ctk.CTkFrame(self.right, fg_color="white"); frame.pack(fill="x", padx=20, pady=5)
            ctk.CTkLabel(frame, text=f"{f}: ", font=("Segoe UI", 13, "bold"), text_color=FONT_COLOR).pack(side="left")
            lbl = ctk.CTkLabel(frame, text="", text_color=FONT_COLOR); lbl.pack(side="left"); self.info_labels[f] = lbl

        ctk.CTkButton(self.right, text="View ID Photo", fg_color="#2b4f53", command=self.view_id_photo).pack(fill="x", padx=40, pady=10)
        ctk.CTkButton(self.right, text="Payment History", fg_color="#2b4f53", command=self.open_payment_history).pack(fill="x", padx=40, pady=5)        
        ctk.CTkButton(self.right, text="Edit Info", fg_color=FONT_COLOR, command=self.edit_tenant_form).pack(fill="x", padx=40, pady=5)
        
        self.refund_btn = ctk.CTkButton(
            self.right, 
            text="Refund Extra Balance", 
            fg_color="#2b4f53",
            command=self.process_refund
        )
        self.refund_btn.pack(fill="x", padx=40, pady=5)

        ctk.CTkButton(self.right, text="Move Out", fg_color=BUTTON_COLOR, command=self.move_out).pack(fill="x", padx=40, pady=5)
        
        self.load_tenants()

    def select_tenant(self, e):
        sel = self.tenants_tree.selection()
        if sel:
            self.selected_tenant = int(sel[0])
            t = fetchone("SELECT * FROM tenants WHERE tenant_id=%s", (self.selected_tenant,))
            
            balance = to_decimal(t['balance'])
            self.info_labels["Balance"].configure(text=f"Php {balance:.2f}")

            if balance < 0:
                self.info_labels["Balance"].configure(text_color="#2b4f53")
            elif balance > 0:
                self.info_labels["Balance"].configure(text_color=WARNING_COLOR)
            else:
                self.info_labels["Balance"].configure(text_color=FONT_COLOR)

            self.info_labels["Name"].configure(text=f"{t['first_name']} {t['last_name']}")
            self.info_labels["Contact"].configure(text=t["contact"])
            self.info_labels["Room"].configure(text=t["room_number"])
            self.info_labels["Monthly Rent"].configure(text=f"Php {to_decimal(t['monthly_rent']):.2f}")
            self.info_labels["ID Type"].configure(text=t.get("id_type") or "Not Set")    
    
    def process_refund(self):
        if not self.selected_tenant:
            messagebox.showwarning("Selection", "Please select a tenant first.")
            return

        t = fetchone("SELECT balance FROM tenants WHERE tenant_id=%s", (self.selected_tenant,))
        current_balance = to_decimal(t['balance'])

        if current_balance >= 0:
            messagebox.showinfo("Refund", "This tenant does not have an overpayment (negative balance) to refund.")
            return

        refund_amount = abs(current_balance)

        if messagebox.askyesno("Confirm Refund", f"Refund Php {refund_amount:.2f}?"):
            pid = execute("INSERT INTO payments (amount, payment_date) VALUES (%s, CURDATE())", (-refund_amount,))
            execute("INSERT INTO payment_history (tenant_id, payment_id) VALUES (%s, %s)", (self.selected_tenant, pid))
            
            recompute_tenant(self.selected_tenant)
            self.load_tenants()
            self.refresh_dashboard()
            messagebox.showinfo("Success", f"Refund of Php {refund_amount:.2f} processed. Balance is now 0.00.")
    
    def load_tenants(self):
        for i in self.tenants_tree.get_children(): self.tenants_tree.delete(i)
        rows = fetchall("SELECT * FROM tenants WHERE tenant_status != 'Archived'")
        for r in rows:
            tag = ("Warning",) if r["tenant_status"] == "Warning" else ()
            self.tenants_tree.insert("", "end", iid=r["tenant_id"], values=(f"{r['first_name']} {r['last_name']}", r["room_number"], r["move_in"], r["tenant_status"]), tags=tag)

    def view_id_photo(self, from_archive=False):
        tid = self.selected_archived if from_archive else self.selected_tenant
        
        if not tid: 
            messagebox.showinfo("Selection", "Please select a tenant from the list first.")
            return
            
        t = fetchone("SELECT id_pic FROM tenants WHERE tenant_id=%s", (tid,))
        path = os.path.join(UPLOAD_FOLDER, t['id_pic']) if t and t['id_pic'] != "none.jpg" else None
        
        if path and os.path.exists(path):
            win = ctk.CTkToplevel(self)
            win.title("Valid Identification Card")
            win.configure(fg_color=WINDOW_BG)
            win.attributes("-topmost", True) 
            self.center_window(520, 550, win)
            
            img = Image.open(path)
            img.thumbnail((500, 500))
            ctk_img = ctk.CTkImage(light_image=img, size=img.size)
            
            ctk.CTkLabel(win, image=ctk_img, text="").pack(padx=10, pady=10)
        else: 
            messagebox.showinfo("ID Photo", "No ID image was uploaded for this tenant.")
            
    def tenant_window(self, mode="Add"):
        win = ctk.CTkToplevel(self); self.center_window(480, 600, win)
        win.configure(fg_color=WINDOW_BG)
        win.grab_set()
        if mode == "Add":
            win.title("Add New Tenant")
        else:
            win.title("Edit Tenant Information")
        scroll = ctk.CTkScrollableFrame(win, fg_color=WINDOW_BG, corner_radius=0, scrollbar_button_color=FONT_COLOR, scrollbar_button_hover_color="#3d6e73"
        )
        scroll.pack(fill="both", expand=True, padx=10, pady=10)        
        self.temp_image_path = None
        fields = ["First Name", "Last Name", "Contact", "Room Number", "Monthly Rent", "Deposit", "Move In (YYYY-MM-DD)"]
        entries = {}
        curr = fetchone("SELECT * FROM tenants WHERE tenant_id=%s", (self.selected_tenant,)) if mode == "Edit" else None
        for f in fields:
            ctk.CTkLabel(scroll, text=f, font=FONT_HEADING).pack(pady=(10,0))
            e = ctk.CTkEntry(scroll, width=300); e.pack(pady=5); entries[f] = e
            if curr:
                mapping = {"First Name":"first_name", "Last Name":"last_name", "Contact":"contact", "Room Number":"room_number", "Monthly Rent":"monthly_rent", "Deposit":"deposit", "Move In (YYYY-MM-DD)":"move_in"}
                e.insert(0, str(curr.get(mapping[f]) or ""))
        
        id_type = ctk.CTkOptionMenu(scroll, values=["National ID", "Student ID", "Passport", "Drivers License"])
        id_type.pack(pady=10); id_type.set(curr['id_type'] if curr else "National ID")

        def pick_img():
            self.temp_image_path = filedialog.askopenfilename()
        ctk.CTkButton(scroll, text="Upload ID Photo", command=pick_img).pack(pady=10)

        def save():
            fname, lname = entries["First Name"].get(), entries["Last Name"].get()
            move_in_val = entries["Move In (YYYY-MM-DD)"].get()
            
            img_name = curr['id_pic'] if curr else "none.jpg"
            
            if self.temp_image_path:
                img_name = f"{fname}_{lname}_ID.jpg"
                destination = os.path.join(UPLOAD_FOLDER, img_name)
                
                try:
                    shutil.copy(self.temp_image_path, destination)
                except Exception as e:
                    messagebox.showerror("Upload Error", f"Could not save image: {e}")
                    return

            args = (fname, lname, entries["Contact"].get(), entries["Room Number"].get(), 
                    entries["Monthly Rent"].get(), entries["Deposit"].get(), 
                    move_in_val, id_type.get(), img_name)
            
            if mode == "Add": 
                execute("INSERT INTO tenants (first_name, last_name, contact, room_number, monthly_rent, deposit, move_in, id_type, id_pic, tenant_status) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,'Renting')", args)
            else: 
                execute("UPDATE tenants SET first_name=%s, last_name=%s, contact=%s, room_number=%s, monthly_rent=%s, deposit=%s, move_in=%s, id_type=%s, id_pic=%s WHERE tenant_id=%s", args + (self.selected_tenant,))
            
            update_all_tenants()
            self.load_tenants()
            win.destroy()
            self.refresh_dashboard()        
        ctk.CTkButton(scroll, text="Save", command=save, fg_color=FONT_COLOR).pack(pady=20)

    def add_tenant_form(self): self.tenant_window("Add")
    def edit_tenant_form(self):
        if not self.selected_tenant:
            messagebox.showwarning("No Selection", "Please select a tenant from the list before clicking Edit.")
            return
        self.tenant_window("Edit")

    def open_payment_history(self):
        if not self.selected_tenant: return
        t = fetchone("SELECT first_name, last_name FROM tenants WHERE tenant_id=%s", (self.selected_tenant,))
        
        win = ctk.CTkToplevel(self)
        win.title(f"Payment History - {t['first_name']}")
        self.center_window(550, 600, win)
        win.configure(fg_color=WINDOW_BG)
        
        win.lift()
        win.focus_force()
        
        ctk.CTkLabel(win, text=f"Payments: {t['first_name']}", font=FONT_HEADING, text_color=FONT_COLOR).pack(pady=15)
        
        tree_frame = ctk.CTkFrame(win, fg_color="white")
        tree_frame.pack(fill="both", expand=True, padx=20)

        tree = ttk.Treeview(tree_frame, columns=("date", "amt"), show="headings", height=10)
        tree.heading("date", text="Date")
        tree.heading("amt", text="Amount")
        tree.pack(fill="both", expand=True)

        def load_history_data():
            for i in tree.get_children(): 
                tree.delete(i)
                
            tenant_data = fetchone("SELECT move_in, deposit FROM tenants WHERE tenant_id=%s", (self.selected_tenant,))
                
            if tenant_data and tenant_data['deposit']:
                dep_date = tenant_data['move_in'] if tenant_data['move_in'] else "Initial"
                tree.insert("", "end", values=(dep_date, f"Php {to_decimal(tenant_data['deposit']):.2f}"), tags=("DepositTag",))
                tree.tag_configure("DepositTag", font=("Segoe UI", 10, "italic"), foreground="#2e7d32")

            query = """SELECT p.payment_date, p.amount FROM payments p JOIN payment_history ph ON p.payment_id = ph.payment_id WHERE ph.tenant_id = %s ORDER BY p.payment_date DESC"""
            payments = fetchall(query, (self.selected_tenant,))
                
            for p in payments:
                tree.insert("", "end", values=(p['payment_date'], f"Php {to_decimal(p['amount']):.2f}"))

        load_history_data()

        ctk.CTkButton(win, text="+ New Payment", fg_color=FONT_COLOR,
                      command=lambda: self.add_payment_window(callback=load_history_data)
                      ).pack(pady=20)

    def add_payment_window(self, callback=None):
        win = ctk.CTkToplevel(self)
        win.title("Add Payment")
        self.center_window(300, 200, win)
        win.configure(fg_color=WINDOW_BG)
        
        win.attributes("-topmost", True) 
        win.lift()
        win.focus_force()
        
        ctk.CTkLabel(win, text="Amount:", font=FONT_HEADING, text_color=FONT_COLOR).pack(pady=10)
        amt = ctk.CTkEntry(win, fg_color="white", text_color="black")
        amt.pack()
        amt.focus_set()
        
        def confirm():
            val = amt.get()
            if not val: return
            
            try:
                num_val = float(val)
            except ValueError:
                messagebox.showerror("Error", "Please enter a valid numeric amount.")
                return

            if num_val < 0:
                confirm_refund = messagebox.askyesno("Confirm Refund", 
                    f"You entered a negative amount (Php {abs(num_val):.2f}).\n\n"
                    "This will reduce the tenant's total paid credits. Is this a refund?")
                if not confirm_refund:
                    return

            pid = execute("INSERT INTO payments (amount, payment_date) VALUES (%s, CURDATE())", (val,))
            execute("INSERT INTO payment_history (tenant_id, payment_id) VALUES (%s, %s)", (self.selected_tenant, pid))
            
            recompute_tenant(self.selected_tenant)
            self.load_tenants()
            self.refresh_dashboard()
            
            if callback:
                callback() 
            
            win.destroy()
            
        ctk.CTkButton(win, text="Confirm", fg_color=FONT_COLOR, command=confirm).pack(pady=20)
    
    def move_out(self):
        if self.selected_tenant and messagebox.askyesno("Confirm", "Archive?"):
            execute("UPDATE tenants SET tenant_status='Archived', move_out=CURDATE() WHERE tenant_id=%s", (self.selected_tenant,))
            self.load_tenants(); self.load_archived()

    def build_archive_tab(self):
        tab = self.tabs.tab("Archive")
        tab.configure(fg_color=WINDOW_BG)
        
        left = ctk.CTkFrame(tab, fg_color=WINDOW_BG)
        left.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        cols = ("Name", "Room", "Out")
        self.archive_tree = ttk.Treeview(left, columns=cols, show="headings", height=20)
        self.archive_tree.heading("Name", text="Tenant Name")
        self.archive_tree.heading("Room", text="Room")
        self.archive_tree.heading("Out", text="Date Moved Out")
        self.archive_tree.pack(fill="both", expand=True)
        self.archive_tree.bind("<<TreeviewSelect>>", self.select_archived_tenant)

        side_bar = ctk.CTkFrame(tab, fg_color="white", corner_radius=15, width=220)
        side_bar.pack(side="right", fill="y", padx=10, pady=50)

        ctk.CTkLabel(side_bar, text="Archive Records", font=FONT_HEADING, text_color=FONT_COLOR).pack(pady=20, padx=20)
        ctk.CTkButton(side_bar, text="View ID Photo", fg_color="#5a7d7f",  command=lambda: self.view_id_photo(from_archive=True)).pack(fill="x", padx=20, pady=10)        
        ctk.CTkButton(side_bar, text="Restore to Active", fg_color=FONT_COLOR, command=self.restore_tenant).pack(fill="x", padx=20, pady=10)
        ctk.CTkButton(side_bar, text="View Payment History", fg_color="#5a7d7f", command=lambda: self.open_payment_history(from_archive=True)).pack(fill="x", padx=20, pady=10)

        self.load_archived()

    def select_archived_tenant(self, e):
        sel = self.archive_tree.selection()
        if sel:
            self.selected_archived = int(sel[0])

    def load_archived(self):
        for i in self.archive_tree.get_children(): self.archive_tree.delete(i)
        rows = fetchall("SELECT * FROM tenants WHERE tenant_status='Archived'")
        for r in rows:
            name = f"{r['first_name']} {r['last_name']}"
            self.archive_tree.insert("", "end", iid=r["tenant_id"], values=(name, r['room_number'], r['move_out']))

    def restore_tenant(self):
        if not hasattr(self, 'selected_archived') or not self.selected_archived:
            messagebox.showwarning("Selection", "Please select a tenant from the list first.")
            return
            
        if messagebox.askyesno("Restore", "Move this tenant back to the Active Tenants list?"):
            execute("UPDATE tenants SET tenant_status='Renting', move_out=NULL WHERE tenant_id=%s", (self.selected_archived,))
            
            self.load_archived()  
            self.load_tenants()       
            self.refresh_dashboard()  
            self.selected_archived = None 
            messagebox.showinfo("Success", "Tenant has been restored.")
if __name__ == "__main__":
    LoginWindow().mainloop()