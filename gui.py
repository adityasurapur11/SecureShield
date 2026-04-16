import tkinter as tk
from tkinter import messagebox, filedialog, ttk
from auth import AuthManager
from encryption import EncryptionManager
from database import log_activity, get_user_logs
import os

class SecureShieldApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SecureShield - Authentication & File Encryption")
        self.root.geometry("650x550")
        
        self.auth_manager = AuthManager()
        
        # Setup container string vars
        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()
        
        # Set up frames
        self.login_frame = tk.Frame(self.root)
        self.register_frame = tk.Frame(self.root)
        self.dashboard_frame = tk.Frame(self.root)
        
        self.create_login_frame()
        self.create_register_frame()
        self.create_dashboard_frame()
        
        self.show_frame(self.login_frame)
        
    def show_frame(self, frame):
        """Helper to show a specific frame and hide others"""
        for f in (self.login_frame, self.register_frame, self.dashboard_frame):
            f.pack_forget()
        frame.pack(fill='both', expand=True)
        if frame == self.dashboard_frame:
            self.refresh_logs()
            
    # --- Login Frame ---
    def create_login_frame(self):
        tk.Label(self.login_frame, text="Login to SecureShield", font=("Arial", 18, "bold")).pack(pady=40)
        
        tk.Label(self.login_frame, text="Username:", font=("Arial", 12)).pack(pady=5)
        tk.Entry(self.login_frame, textvariable=self.username_var, font=("Arial", 12)).pack(pady=5)
        
        tk.Label(self.login_frame, text="Password:", font=("Arial", 12)).pack(pady=5)
        tk.Entry(self.login_frame, textvariable=self.password_var, show="*", font=("Arial", 12)).pack(pady=5)
        
        tk.Button(self.login_frame, text="Login", command=self.login, width=20, font=("Arial", 11)).pack(pady=20)
        tk.Button(self.login_frame, text="New User? Register Here", command=lambda: self.show_frame(self.register_frame), font=("Arial", 10)).pack()

    def login(self):
        username = self.username_var.get()
        password = self.password_var.get()
        success, msg = self.auth_manager.login_user(username, password)
        if success:
            messagebox.showinfo("Success", msg)
            self.password_var.set("")
            self.show_frame(self.dashboard_frame)
        else:
            messagebox.showerror("Error", msg)

    # --- Register Frame ---
    def create_register_frame(self):
        tk.Label(self.register_frame, text="Register New Account", font=("Arial", 18, "bold")).pack(pady=40)
        
        tk.Label(self.register_frame, text="Username:", font=("Arial", 12)).pack(pady=5)
        tk.Entry(self.register_frame, textvariable=self.username_var, font=("Arial", 12)).pack(pady=5)
        
        tk.Label(self.register_frame, text="Password:", font=("Arial", 12)).pack(pady=5)
        tk.Entry(self.register_frame, textvariable=self.password_var, show="*", font=("Arial", 12)).pack(pady=5)
        
        tk.Button(self.register_frame, text="Register", command=self.register, width=20, font=("Arial", 11)).pack(pady=20)
        tk.Button(self.register_frame, text="Back to Login", command=lambda: self.show_frame(self.login_frame), font=("Arial", 10)).pack()

    def register(self):
        username = self.username_var.get()
        password = self.password_var.get()
        success, msg = self.auth_manager.register_user(username, password)
        if success:
            messagebox.showinfo("Success", msg)
            self.username_var.set("")
            self.password_var.set("")
            self.show_frame(self.login_frame)
        else:
            messagebox.showerror("Error", msg)

    # --- Dashboard Frame ---
    def create_dashboard_frame(self):
        header_frame = tk.Frame(self.dashboard_frame)
        header_frame.pack(fill='x', pady=10)
        
        tk.Label(header_frame, text="SecureShield Dashboard", font=("Arial", 16, "bold")).pack(side='left', padx=20)
        tk.Button(header_frame, text="Logout", command=self.logout, font=("Arial", 10)).pack(side='right', padx=20)
        
        # Notebook for tabs
        notebook = ttk.Notebook(self.dashboard_frame)
        notebook.pack(fill='both', expand=True, padx=20, pady=10)
        
        file_tab = tk.Frame(notebook)
        logs_tab = tk.Frame(notebook)
        notebook.add(file_tab, text="File Encryption/Decryption")
        notebook.add(logs_tab, text="Activity Logs")
        
        # --- File Tab ---
        self.filepath_var = tk.StringVar()
        self.key_var = tk.StringVar()
        
        tk.Label(file_tab, text="Selected File:", font=("Arial", 11)).grid(row=0, column=0, sticky='w', pady=20, padx=10)
        tk.Entry(file_tab, textvariable=self.filepath_var, width=40, state='readonly').grid(row=0, column=1)
        tk.Button(file_tab, text="Browse Data...", command=self.browse_file).grid(row=0, column=2, padx=10)
        
        tk.Label(file_tab, text="AES Enc. Key:", font=("Arial", 11)).grid(row=1, column=0, sticky='w', pady=10, padx=10)
        tk.Entry(file_tab, textvariable=self.key_var, width=40).grid(row=1, column=1)
        tk.Button(file_tab, text="Generate Key", command=self.generate_key).grid(row=1, column=2, padx=10)
        
        buttons_frame = tk.Frame(file_tab)
        buttons_frame.grid(row=2, column=1, pady=30, sticky='w')
        
        tk.Button(buttons_frame, text="Encrypt & Save", command=self.encrypt_action, width=15, bg="lightgreen").pack(side='left', padx=10)
        tk.Button(buttons_frame, text="Decrypt & Save", command=self.decrypt_action, width=15, bg="lightblue").pack(side='right', padx=10)
        
        # --- Logs Tab ---
        self.logs_tree = ttk.Treeview(logs_tab, columns=("Action", "Timestamp"), show="headings")
        self.logs_tree.heading("Action", text="Action Performed")
        self.logs_tree.heading("Timestamp", text="Timestamp")
        self.logs_tree.column("Action", width=300)
        self.logs_tree.column("Timestamp", width=200)
        
        scrollbar = ttk.Scrollbar(logs_tab, orient="vertical", command=self.logs_tree.yview)
        self.logs_tree.configure(yscrollcommand=scrollbar.set)
        
        self.logs_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

    def logout(self):
        self.auth_manager.logout_user()
        self.username_var.set("")
        self.filepath_var.set("")
        self.key_var.set("")
        self.show_frame(self.login_frame)

    def browse_file(self):
        filepath = filedialog.askopenfilename(title="Select File to Encrypt or Decrypt")
        if filepath:
            self.filepath_var.set(filepath)

    def generate_key(self):
        key = EncryptionManager.generate_key()
        self.key_var.set(key.decode('utf-8'))
        messagebox.showinfo("Key Generated", "A new securely generated AES key has been placed in the key box. Ensure you save it somewhere safe if encrypting!")

    def encrypt_action(self):
        filepath = self.filepath_var.get()
        key_str = self.key_var.get()
        if not filepath or not key_str:
            messagebox.showerror("Error", "Please select a file and provide an encryption key.")
            return
            
        output_filepath = filedialog.asksaveasfilename(defaultextension=".enc",
                                                       initialfile=os.path.basename(filepath) + ".enc",
                                                       title="Download / Save Encrypted File As")
        if not output_filepath:
            return
            
        try:
            key_bytes = key_str.encode('utf-8')
            success, msg = EncryptionManager.encrypt_file(filepath, output_filepath, key_bytes)
            
            if success:
                # Compute SHA-256 for the unencrypted file as baseline integrity reference
                sha256 = EncryptionManager.compute_sha256(filepath)
                log_activity(self.auth_manager.current_user, f"Encrypted file: {os.path.basename(filepath)}")
                self.refresh_logs()
                messagebox.showinfo("Success", f"{msg}\n\nSaved as: {output_filepath}\n\nOriginal file SHA-256 Hash:\n{sha256}")
            else:
                messagebox.showerror("Error", msg)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def decrypt_action(self):
        filepath = self.filepath_var.get()
        key_str = self.key_var.get()
        if not filepath or not key_str:
            messagebox.showerror("Error", "Please select an encrypted file and provide the decryption key.")
            return
            
        output_filepath = filedialog.asksaveasfilename(title="Download / Save Decrypted File As",
                                                       initialfile=os.path.basename(filepath).replace(".enc", ""))
        if not output_filepath:
            return
            
        try:
            key_bytes = key_str.encode('utf-8')
            success, msg = EncryptionManager.decrypt_file(filepath, output_filepath, key_bytes)
            
            if success:
                # Compute SHA-256 of the decrypted file to allow integrity match
                sha256 = EncryptionManager.compute_sha256(output_filepath)
                log_activity(self.auth_manager.current_user, f"Decrypted file: {os.path.basename(output_filepath)}")
                self.refresh_logs()
                messagebox.showinfo("Success", f"{msg}\n\nSaved as: {output_filepath}\n\nDecrypted file SHA-256 Hash:\n{sha256}\n\n(Compare this with the original SHA-256 hash to ensure integrity)")
            else:
                messagebox.showerror("Error", msg)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to decrypt carefully verify the key.\nDetails: {str(e)}")
            
    def refresh_logs(self):
        if not self.auth_manager.is_logged_in():
            return
            
        for i in self.logs_tree.get_children():
            self.logs_tree.delete(i)
            
        logs = get_user_logs(self.auth_manager.current_user)
        for log in logs:
            self.logs_tree.insert("", "end", values=(log['action'], log['timestamp']))
