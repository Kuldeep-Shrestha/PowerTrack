import tkinter as tk
from tkinter import ttk, messagebox

def show_registration_only():
    root = tk.Tk()
    root.title("PowerTrack - Registration")
    root.geometry("1400x850")
    root.configure(bg='#f5f5f5')
    
    main = tk.Frame(root, bg='#f5f5f5')
    main.pack(expand=True, fill='both')
    
    # Center the registration form
    container = tk.Frame(main, bg='white', padx=40, pady=30, relief='solid', bd=1)
    container.place(relx=0.5, rely=0.5, anchor='center')
    
    # Title
    tk.Label(container, text="Create Your Account", font=('Arial', 24, 'bold'),
            bg='white', fg='#2c3e50').pack(pady=(0, 20))
    
    # Form frame
    form = tk.Frame(container, bg='white')
    form.pack(padx=10, pady=5)
    
    # Full Name
    tk.Label(form, text="Full Name:*", font=('Arial', 11),
            bg='white', fg='#2c3e50').grid(row=0, column=0, sticky='w', pady=5)
    full_name_entry = tk.Entry(form, font=('Arial', 11), width=30, bd=2, relief='solid')
    full_name_entry.grid(row=0, column=1, pady=5, padx=(10, 0))
    
    # Username
    tk.Label(form, text="Username:*", font=('Arial', 11),
            bg='white', fg='#2c3e50').grid(row=1, column=0, sticky='w', pady=5)
    username_entry = tk.Entry(form, font=('Arial', 11), width=30, bd=2, relief='solid')
    username_entry.grid(row=1, column=1, pady=5, padx=(10, 0))
    
    # Email
    tk.Label(form, text="Email:*", font=('Arial', 11),
            bg='white', fg='#2c3e50').grid(row=2, column=0, sticky='w', pady=5)
    email_entry = tk.Entry(form, font=('Arial', 11), width=30, bd=2, relief='solid')
    email_entry.grid(row=2, column=1, pady=5, padx=(10, 0))
    
    # Password
    tk.Label(form, text="Password:*", font=('Arial', 11),
            bg='white', fg='#2c3e50').grid(row=3, column=0, sticky='w', pady=5)
    password_entry = tk.Entry(form, font=('Arial', 11), width=30, show='*', bd=2, relief='solid')
    password_entry.grid(row=3, column=1, pady=5, padx=(10, 0))
    
    # Confirm Password
    tk.Label(form, text="Confirm Password:*", font=('Arial', 11),
            bg='white', fg='#2c3e50').grid(row=4, column=0, sticky='w', pady=5)
    confirm_entry = tk.Entry(form, font=('Arial', 11), width=30, show='*', bd=2, relief='solid')
    confirm_entry.grid(row=4, column=1, pady=5, padx=(10, 0))
    
    # Age
    tk.Label(form, text="Age:", font=('Arial', 11),
            bg='white', fg='#2c3e50').grid(row=5, column=0, sticky='w', pady=5)
    age_entry = tk.Entry(form, font=('Arial', 11), width=30, bd=2, relief='solid')
    age_entry.grid(row=5, column=1, pady=5, padx=(10, 0))
    
    # Weight
    tk.Label(form, text="Weight (kg):", font=('Arial', 11),
            bg='white', fg='#2c3e50').grid(row=6, column=0, sticky='w', pady=5)
    weight_entry = tk.Entry(form, font=('Arial', 11), width=30, bd=2, relief='solid')
    weight_entry.grid(row=6, column=1, pady=5, padx=(10, 0))
    
    # Height
    tk.Label(form, text="Height (cm):", font=('Arial', 11),
            bg='white', fg='#2c3e50').grid(row=7, column=0, sticky='w', pady=5)
    height_entry = tk.Entry(form, font=('Arial', 11), width=30, bd=2, relief='solid')
    height_entry.grid(row=7, column=1, pady=5, padx=(10, 0))
    
    # Experience Level
    tk.Label(form, text="Experience Level:", font=('Arial', 11),
            bg='white', fg='#2c3e50').grid(row=8, column=0, sticky='w', pady=5)
    experience_combo = ttk.Combobox(form, values=['Beginner', 'Intermediate', 'Advanced'], width=27)
    experience_combo.grid(row=8, column=1, pady=5, padx=(10, 0))
    experience_combo.set('Beginner')
    
    # Button frame
    button_frame = tk.Frame(container, bg='white')
    button_frame.pack(pady=(20, 5))
    
    # Create Account button
    tk.Button(button_frame, text="Create Account", font=('Arial', 12, 'bold'),
             bg='#2ecc71', fg='white', padx=40, pady=10, bd=0,
             command=lambda: messagebox.showinfo("Success", "Account created!")).pack()
    
    # Back to Login button
    tk.Button(button_frame, text="Back to Login", font=('Arial', 10),
             bg='#3498db', fg='white', padx=20, pady=5, bd=0,
             command=lambda: messagebox.showinfo("Info", "Go to login page")).pack(pady=(5, 0))
    
    root.mainloop()

if __name__ == "__main__":
    show_registration_only()