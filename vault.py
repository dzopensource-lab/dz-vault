import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import hashlib
import base64
import random
import string
import webbrowser
import os
import sys
from cryptography.fernet import Fernet

if getattr(sys, 'frozen', False):
    APP_DIR = os.path.dirname(sys.executable)
else:
    APP_DIR = os.path.dirname(os.path.abspath(__file__))

DB_FILE = os.path.join(APP_DIR, "dz_vault.db")
ICON_PATH = os.path.join(APP_DIR, "icon.ico")
GITHUB_URL = "https://github.com/dzopensource-lab/dz-vault"
current_lang = 'fr'

# ====== COLORS ======
BG_MAIN = "#0a0805"       # Very dark background
BG_CARD = "#14100a"       # Slightly lighter for cards
FG_TEXT = "#f5f1e8"       # Off-white
FG_MUTED = "#a89880"      # Beige/Grey
ACCENT = "#d4af37"        # Gold
ACCENT_HOVER = "#b8860b"  # Darker gold
ERROR = "#c0392b"

# ====== FONTS ======
FONT_MAIN = ("Segoe UI", 10)
FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_SUB = ("Segoe UI", 10)
FONT_SMALL = ("Segoe UI", 9)
FONT_BTN = ("Segoe UI", 11, "bold")

LANG = {
    'fr': {
        'title': 'DZ Vault', 'subtitle': 'Gestionnaire de mots de passe sécurisé',
        'master_pwd': 'Mot de passe principal', 'master_pwd_confirm': 'Confirmez le mot de passe',
        'unlock': 'Déverrouiller', 'create_master': 'Créer le coffre-fort',
        'first_time_title': 'Première utilisation',
        'first_time_notice': "⚠️ Ce mot de passe est la CLÉ de votre coffre-fort. Ne l'oubliez pas !",
        'welcome_back': 'Bon retour ! Entrez votre mot de passe principal.',
        'first_time_msg': "ATTENTION — Première utilisation.\n\nCe mot de passe sera la CLÉ de votre coffre-fort.\n\n• Il protège TOUS vos mots de passe.\n• Il ne peut PAS être récupéré s'il est perdu.\n• Il doit contenir au moins 4 caractères.\n\nVoulez-vous continuer ?",
        'pwd_mismatch': 'Les deux mots de passe ne correspondent pas.',
        'wrong_pwd_title': 'Mot de passe incorrect',
        'wrong_pwd_msg': "Le mot de passe principal est incorrect.\n\nLe coffre-fort ne peut pas être déverrouillé.\n\nSi vous avez oublié le mot de passe, vous ne pourrez plus accéder à vos mots de passe enregistrés.",
        'vault_created': "Coffre-fort créé avec succès !\n\nGardez votre mot de passe principal en lieu sûr.",
        'add': '➕ Ajouter', 'copy': '📋 Copier', 'delete': '🗑️ Supprimer',
        'service': 'Service', 'username': 'Identifiant', 'password': 'Mot de passe',
        'generate': 'Générer', 'save': 'Enregistrer',
        'error_req': 'Service et mot de passe requis.', 'error_short': 'Mot de passe trop court (min 4).',
        'warning_sel': 'Sélectionnez une entrée à supprimer.', 'confirm_del': 'Supprimer ce mot de passe ?',
        'copied': 'Mot de passe copié dans le presse-papiers !',
        'developed_by': 'Développé par Oussama Boudinar',
        'col_service': 'Service', 'col_user': 'Identifiant', 'col_pwd': 'Mot de passe',
        'info': 'Info', 'error': 'Erreur'
    },
    'en': {
        'title': 'DZ Vault', 'subtitle': 'Secure Password Manager',
        'master_pwd': 'Master Password', 'master_pwd_confirm': 'Confirm password',
        'unlock': 'Unlock', 'create_master': 'Create vault',
        'first_time_title': 'First use',
        'first_time_notice': "⚠️ This password is the KEY to your vault. Do not forget it!",
        'welcome_back': 'Welcome back! Enter your master password.',
        'first_time_msg': "WARNING — First use.\n\nThis password will be the KEY to your vault.\n\n• It protects ALL your passwords.\n• It CANNOT be recovered if lost.\n• It must be at least 4 characters long.\n\nDo you want to continue?",
        'pwd_mismatch': 'Passwords do not match.',
        'wrong_pwd_title': 'Wrong password',
        'wrong_pwd_msg': "The master password is incorrect.\n\nThe vault cannot be unlocked.\n\nIf you forgot the password, you will not be able to access your saved passwords.",
        'vault_created': "Vault created successfully!\n\nKeep your master password safe.",
        'add': '➕ Add', 'copy': '📋 Copy', 'delete': '🗑️ Delete',
        'service': 'Service', 'username': 'Username', 'password': 'Password',
        'generate': 'Generate', 'save': 'Save',
        'error_req': 'Service and Password required.', 'error_short': 'Password too short (min 4).',
        'warning_sel': 'Select an entry to delete.', 'confirm_del': 'Delete this password?',
        'copied': 'Password copied to clipboard!',
        'developed_by': 'Developed by Oussama Boudinar',
        'col_service': 'Service', 'col_user': 'Username', 'col_pwd': 'Password',
        'info': 'Info', 'error': 'Error'
    },
    'ar': {
        'title': 'DZ Vault', 'subtitle': 'مدير كلمات المرور الآمن',
        'master_pwd': 'كلمة المرور الرئيسية', 'master_pwd_confirm': 'تأكيد كلمة المرور',
        'unlock': 'فتح', 'create_master': 'إنشاء الخزنة',
        'first_time_title': 'الاستخدام الأول',
        'first_time_notice': '⚠️ هذه الكلمة هي مفتاح خزنتك. لا تنساها أبداً!',
        'welcome_back': 'مرحباً بعودتك! أدخل كلمة المرور الرئيسية.',
        'first_time_msg': 'تحذير — الاستخدام الأول.\n\nهذه الكلمة ستكون المفتاح لخزنتك.\n\n• إنها تحمي جميع كلمات المرور الخاصة بك.\n• لا يمكن استعادتها إذا فُقدت.\n• يجب أن تكون 4 أحرف على الأقل.\n\nهل تريد المتابعة؟',
        'pwd_mismatch': 'كلمتا المرور غير متطابقتين.',
        'wrong_pwd_title': 'كلمة مرور خاطئة',
        'wrong_pwd_msg': 'كلمة المرور الرئيسية غير صحيحة.\n\nلا يمكن فتح الخزنة.\n\nإذا نسيت كلمة المرور، لن تتمكن من الوصول إلى كلمات المرور المحفوظة.',
        'vault_created': 'تم إنشاء الخزنة بنجاح!\n\nاحتفظ بكلمة المرور الرئيسية في مكان آمن.',
        'add': '➕ إضافة', 'copy': '📋 نسخ', 'delete': '🗑️ حذف',
        'service': 'الخدمة', 'username': 'اسم المستخدم', 'password': 'كلمة المرور',
        'generate': 'توليد', 'save': 'حفظ',
        'error_req': 'الخدمة وكلمة المرور مطلوبتان.', 'error_short': 'كلمة المرور قصيرة جداً (4 أحرف على الأقل).',
        'warning_sel': 'اختر عنصراً لحذفه.', 'confirm_del': 'هل تريد حذف كلمة المرور هذه؟',
        'copied': 'تم نسخ كلمة المرور إلى الحافظة!',
        'developed_by': 'تطوير أسامة بودينار',
        'col_service': 'الخدمة', 'col_user': 'اسم المستخدم', 'col_pwd': 'كلمة المرور',
        'info': 'معلومة', 'error': 'خطأ'
    }
}

def apply_icon(window):
    if os.path.exists(ICON_PATH):
        try:
            window.iconbitmap(ICON_PATH)
        except:
            pass

def get_key(password):
    digest = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(digest)

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS vault (id INTEGER PRIMARY KEY, service TEXT, username TEXT, password BLOB)")
    c.execute("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value BLOB)")
    conn.commit()
    conn.close()

def has_master_password():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT value FROM settings WHERE key='verification'")
    row = c.fetchone()
    conn.close()
    return row is not None

def set_master_password(key):
    f = Fernet(key)
    token = f.encrypt(b"DZ_VAULT_VERIFY_TOKEN_2026")
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO settings (key, value) VALUES ('verification', ?)", (token,))
    conn.commit()
    conn.close()

def verify_master_password(key):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT value FROM settings WHERE key='verification'")
    row = c.fetchone()
    conn.close()
    if not row: return False
    try:
        f = Fernet(key)
        f.decrypt(row[0])
        return True
    except:
        return False

def save_password(service, username, password, key):
    f = Fernet(key)
    encrypted = f.encrypt(password.encode())
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("INSERT INTO vault (service, username, password) VALUES (?, ?, ?)", (service, username, encrypted))
    conn.commit()
    conn.close()

def get_passwords(key):
    f = Fernet(key)
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("SELECT id, service, username, password FROM vault")
    rows = c.fetchall()
    conn.close()
    results = []
    for row in rows:
        try:
            decrypted = f.decrypt(row[3]).decode()
            results.append((row[0], row[1], row[2], decrypted))
        except:
            results.append((row[0], row[1], row[2], "Error"))
    return results

def delete_password(id):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute("DELETE FROM vault WHERE id=?", (id,))
    conn.commit()
    conn.close()

def create_footer(parent):
    footer = tk.Frame(parent, bg=BG_MAIN)
    footer.pack(side="bottom", pady=15)
    
    tk.Label(footer, text=LANG[current_lang]['developed_by'], bg=BG_MAIN, fg=FG_MUTED, font=FONT_SMALL).pack()
    
    link = tk.Label(footer, text="github.com/dzopensource-lab/dz-vault", bg=BG_MAIN, fg=ACCENT, font=("Segoe UI", 9, "underline"), cursor="hand2")
    link.pack()
    link.bind("<Button-1>", lambda e: webbrowser.open(GITHUB_URL))

def set_lang(lang, root, key=None):
    global current_lang
    current_lang = lang
    if key:
        create_main_ui(root, key)
    else:
        create_login_ui(root)

def create_login_ui(root):
    for widget in root.winfo_children():
        widget.destroy()
    root.geometry("450x550")
    t = LANG[current_lang]

    # Lang Bar
    lang_frame = tk.Frame(root, bg=BG_MAIN)
    lang_frame.pack(fill="x", pady=5, padx=10)
    for l in [('fr', 'FR'), ('en', 'EN'), ('ar', 'AR')]:
        tk.Button(lang_frame, text=l[1], bg=BG_CARD, fg=ACCENT, width=4, relief="flat", 
                  command=lambda x=l[0]: set_lang(x, root)).pack(side="left", padx=2)

    # Main Card
    card = tk.Frame(root, bg=BG_CARD, padx=30, pady=30, highlightbackground=ACCENT, highlightthickness=1)
    card.pack(pady=20, padx=40, fill="both", expand=True)

    tk.Label(card, text="🔐 " + t['title'], bg=BG_CARD, fg=ACCENT, font=FONT_TITLE).pack(pady=(0, 5))
    tk.Label(card, text=t['subtitle'], bg=BG_CARD, fg=FG_MUTED, font=FONT_SUB).pack(pady=(0, 20))

    init_db()
    is_first = not has_master_password()

    if is_first:
        tk.Label(card, text=t['first_time_title'], bg=ACCENT, fg=BG_MAIN, font=("Segoe UI", 10, "bold"), padx=10, pady=3).pack(pady=(0, 10))
        tk.Label(card, text=t['first_time_notice'], bg=ERROR, fg="white", font=("Segoe UI", 9, "bold"), padx=10, pady=8, wraplength=300, justify="center").pack(pady=(0, 15))
    else:
        tk.Label(card, text=t['welcome_back'], bg=BG_CARD, fg=FG_MUTED, font=FONT_SUB, wraplength=300, justify="center").pack(pady=(0, 15))

    tk.Label(card, text=t['master_pwd'], bg=BG_CARD, fg=FG_TEXT, font=FONT_MAIN).pack(anchor="w")
    pwd_entry = tk.Entry(card, show="*", font=FONT_MAIN, bg="#1a1410", fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat")
    pwd_entry.pack(fill="x", pady=(5, 15), ipady=5)
    pwd_entry.focus()

    confirm_entry = None
    if is_first:
        tk.Label(card, text=t['master_pwd_confirm'], bg=BG_CARD, fg=FG_TEXT, font=FONT_MAIN).pack(anchor="w")
        confirm_entry = tk.Entry(card, show="*", font=FONT_MAIN, bg="#1a1410", fg=FG_TEXT, insertbackground=FG_TEXT, relief="flat")
        confirm_entry.pack(fill="x", pady=(5, 15), ipady=5)

    def attempt_login(event=None):
        pwd = pwd_entry.get()
        if len(pwd) < 4:
            messagebox.showerror(t['error'], t['error_short'])
            return

        key = get_key(pwd)

        if is_first:
            if confirm_entry is not None and pwd != confirm_entry.get():
                messagebox.showerror(t['error'], t['pwd_mismatch'])
                return
            confirm = messagebox.askyesno(t['first_time_title'], t['first_time_msg'])
            if not confirm: return
            set_master_password(key)
            messagebox.showinfo(t['info'], t['vault_created'])
            create_main_ui(root, key)
        else:
            if verify_master_password(key):
                create_main_ui(root, key)
            else:
                messagebox.showerror(t['wrong_pwd_title'], t['wrong_pwd_msg'])
                pwd_entry.delete(0, tk.END)
                pwd_entry.focus()

    btn_text = t['create_master'] if is_first else t['unlock']
    btn = tk.Button(card, text=btn_text, bg=ACCENT, fg=BG_MAIN, font=FONT_BTN, relief="flat", cursor="hand2", command=attempt_login)
    btn.pack(fill="x", pady=10, ipady=8)
    
    # Hover effect for button
    btn.bind("<Enter>", lambda e: btn.config(bg=ACCENT_HOVER))
    btn.bind("<Leave>", lambda e: btn.config(bg=ACCENT))

    pwd_entry.bind("<Return>", attempt_login)
    if confirm_entry is not None:
        confirm_entry.bind("<Return>", attempt_login)

    create_footer(root)

def create_main_ui(root, key):
    for widget in root.winfo_children():
        widget.destroy()
    root.geometry("700x600")
    t = LANG[current_lang]

    # Top Bar (Lang)
    lang_frame = tk.Frame(root, bg=BG_MAIN)
    lang_frame.pack(fill="x", pady=5, padx=10)
    for l in [('fr', 'FR'), ('en', 'EN'), ('ar', 'AR')]:
        tk.Button(lang_frame, text=l[1], bg=BG_CARD, fg=ACCENT, width=4, relief="flat", 
                  command=lambda x=l[0]: set_lang(x, root, key)).pack(side="left", padx=2)

    # Header
    header = tk.Frame(root, bg=BG_MAIN)
    header.pack(pady=15)
    tk.Label(header, text="🔐 " + t['title'], bg=BG_MAIN, fg=ACCENT, font=FONT_TITLE).pack()
    tk.Label(header, text=t['subtitle'], bg=BG_MAIN, fg=FG_MUTED, font=FONT_SUB).pack()

    # Table Frame
    tree_frame = tk.Frame(root, bg=BG_CARD, highlightbackground=ACCENT, highlightthickness=1)
    tree_frame.pack(fill="both", expand=True, padx=40, pady=10)
    tree_frame.pack_propagate(False)

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview", background=BG_CARD, foreground=FG_TEXT, fieldbackground=BG_CARD, rowheight=35, font=FONT_MAIN, borderwidth=0)
    style.configure("Treeview.Heading", background=BG_MAIN, foreground=ACCENT, font=("Segoe UI", 10, "bold"), borderwidth=0)
    style.map("Treeview", background=[("selected", "#333")])

    tree = ttk.Treeview(tree_frame, columns=("Service", "Username", "Password"), show="headings")
    tree.heading("Service", text=t['col_service'])
    tree.heading("Username", text=t['col_user'])
    tree.heading("Password", text=t['col_pwd'])
    tree.column("Service", width=180, anchor="w")
    tree.column("Username", width=200, anchor="w")
    tree.column("Password", width=200, anchor="w")

    scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    tree.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)
    scrollbar.pack(side="right", fill="y", pady=10, padx=(0, 10))

    def refresh_tree():
        for item in tree.get_children():
            tree.delete(item)
        for row in get_passwords(key):
            tree.insert("", "end", values=(row[1], row[2], row[3]), tags=(row[0],))

    refresh_tree()

    # Bottom Buttons
    bottom = tk.Frame(root, bg=BG_MAIN)
    bottom.pack(fill="x", padx=40, pady=10)

    def add_entry():
        win = tk.Toplevel(root)
        apply_icon(win)
        win.transient(root) # Inherits root's icon automatically
        win.title(t['add'])
        win.geometry("400x350")
        win.configure(bg=BG_MAIN)

        card = tk.Frame(win, bg=BG_CARD, padx=20, pady=20, highlightbackground=ACCENT, highlightthickness=1)
        card.pack(fill="both", expand=True, padx=20, pady=20)

        tk.Label(card, text=t['service'], bg=BG_CARD, fg=FG_TEXT, font=FONT_MAIN).pack(anchor="w", pady=(0, 2))
        service_var = tk.StringVar()
        tk.Entry(card, textvariable=service_var, font=FONT_MAIN, bg="#1a1410", fg=FG_TEXT, relief="flat").pack(fill="x", pady=(0, 10), ipady=4)

        tk.Label(card, text=t['username'], bg=BG_CARD, fg=FG_TEXT, font=FONT_MAIN).pack(anchor="w", pady=(0, 2))
        user_var = tk.StringVar()
        tk.Entry(card, textvariable=user_var, font=FONT_MAIN, bg="#1a1410", fg=FG_TEXT, relief="flat").pack(fill="x", pady=(0, 10), ipady=4)

        tk.Label(card, text=t['password'], bg=BG_CARD, fg=FG_TEXT, font=FONT_MAIN).pack(anchor="w", pady=(0, 2))
        
        pwd_frame = tk.Frame(card, bg=BG_CARD)
        pwd_frame.pack(fill="x", pady=(0, 15))
        
        pwd_var = tk.StringVar()
        pwd_entry = tk.Entry(pwd_frame, textvariable=pwd_var, show="*", font=FONT_MAIN, bg="#1a1410", fg=FG_TEXT, relief="flat")
        pwd_entry.pack(side="left", fill="x", expand=True, ipady=4)

        def generate_pwd():
            chars = string.ascii_letters + string.digits + "!@#$%^&*"
            new_pwd = "".join(random.choice(chars) for _ in range(16))
            pwd_var.set(new_pwd)
            pwd_entry.config(show="")
            win.after(3000, lambda: pwd_entry.config(show="*"))

        btn_gen = tk.Button(pwd_frame, text="⚙", bg=BG_MAIN, fg=ACCENT, font=("Segoe UI", 10), relief="flat", cursor="hand2", command=generate_pwd)
        btn_gen.pack(side="right", padx=(5, 0), ipadx=5)

        def save():
            if not service_var.get() or not pwd_var.get():
                messagebox.showerror(t['error'], t['error_req'])
                return
            save_password(service_var.get(), user_var.get(), pwd_var.get(), key)
            refresh_tree()
            win.destroy()

        btn_save = tk.Button(card, text=t['save'], bg=ACCENT, fg=BG_MAIN, font=FONT_BTN, relief="flat", cursor="hand2", command=save)
        btn_save.pack(fill="x", ipady=6)
        btn_save.bind("<Enter>", lambda e: btn_save.config(bg=ACCENT_HOVER))
        btn_save.bind("<Leave>", lambda e: btn_save.config(bg=ACCENT))

    def delete_entry():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning(t['info'], t['warning_sel'])
            return
        item = tree.item(selected[0])
        id_val = item["tags"][0]
        if messagebox.askyesno(t['info'], t['confirm_del']):
            delete_password(id_val)
            refresh_tree()

    def copy_password():
        selected = tree.selection()
        if not selected: return
        item = tree.item(selected[0])
        pwd = item["values"][2]
        root.clipboard_clear()
        root.clipboard_append(pwd)
        messagebox.showinfo(t['info'], t['copied'])

    # Styled Buttons
    for text, cmd, bg, fg in [
        (t['add'], add_entry, ACCENT, BG_MAIN),
        (t['copy'], copy_password, BG_CARD, FG_TEXT),
        (t['delete'], delete_entry, ERROR, "white")
    ]:
        btn = tk.Button(bottom, text=text, bg=bg, fg=fg, font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2", command=cmd)
        btn.pack(side="left", padx=(0, 10), ipadx=10, ipady=5)
        if bg == ACCENT:
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=ACCENT_HOVER))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=ACCENT))

    create_footer(root)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("DZ Vault")
    root.configure(bg=BG_MAIN)
    apply_icon(root)
    create_login_ui(root)
    root.mainloop()