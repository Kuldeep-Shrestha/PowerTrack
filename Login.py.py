import tkinter as tk
from tkinter import messagebox
import sqlite3
import hashlib

class PowerTrackApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PowerTrack - Login")
        self.root.geometry("1400x850")
        self.root.configure(bg='#f5f5f5')
        
        # Initialize database
        self.init_database()
        self.current_user = None
        
        # Show login page
        self.show_login_page()
    
    def init_database(self):
        """Initialize database with users table"""
        conn = sqlite3.connect('powertrack.db')
        cursor = conn.cursor()
        
        cursor.execute('''CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            full_name TEXT NOT NULL,
            age INTEGER,
            weight REAL,
            height REAL,
            experience TEXT,
            created_date TEXT,
            last_login TEXT
        )''')
        
        conn.commit()
        conn.close()
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_login_page(self):
        self.clear_window()
        
        main = tk.Frame(self.root, bg='#f5f5f5')
        main.pack(expand=True, fill='both')
        
        # Center frame
        frame = tk.Frame(main, bg='white', padx=50, pady=50, relief='solid', bd=1)
        frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # Title with icon
        tk.Label(frame, text="💪 PowerTrack", font=('Arial', 32, 'bold'),
                bg='white', fg='#2c3e50').pack()
        tk.Label(frame, text="Your Home Workout Companion", font=('Arial', 14),
                bg='white', fg='#7f8c8d').pack(pady=(0, 30))
        
        # Username field
        tk.Label(frame, text="Username:", font=('Arial', 11),
                bg='white', fg='#2c3e50').pack(anchor='w')
        self.username_entry = tk.Entry(frame, font=('Arial', 11), width=30, bd=2, relief='solid')
        self.username_entry.pack(pady=(0, 10))
        
        # Password field
        tk.Label(frame, text="Password:", font=('Arial', 11),
                bg='white', fg='#2c3e50').pack(anchor='w')
        self.password_entry = tk.Entry(frame, font=('Arial', 11), width=30, show='*', bd=2, relief='solid')
        self.password_entry.pack(pady=(0, 20))
        
        # Buttons frame
        btn_frame = tk.Frame(frame, bg='white')
        btn_frame.pack()
        
        tk.Button(btn_frame, text="Login", font=('Arial', 12, 'bold'),
                 bg='#3498db', fg='white', padx=40, pady=10, bd=0,
                 command=self.login).pack(side='left', padx=5)
        
        tk.Button(btn_frame, text="Register", font=('Arial', 12, 'bold'),
                 bg='#2ecc71', fg='white', padx=40, pady=10, bd=0,
                 command=self.show_register_page).pack(side='left', padx=5)
    
    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        if not username or not password:
            messagebox.showerror("Error", "Please enter username and password")
            return
        
        conn = sqlite3.connect('powertrack.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ? AND password = ?',
                      (username, self.hash_password(password)))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            self.current_user = user
            messagebox.showinfo("Welcome", f"Welcome back, {user[4]}!")
            # In a full app, this would call show_homepage()
        else:
            messagebox.showerror("Error", "Invalid username or password")
    
    def show_register_page(self):
        """Placeholder for registration page"""
        messagebox.showinfo("Info", "Registration page would open here")

def main():
    root = tk.Tk()
    app = PowerTrackApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()