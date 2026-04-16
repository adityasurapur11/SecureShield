import tkinter as tk
from database import init_db
from gui import SecureShieldApp

def main():
    # Initialize the corresponding SQLite database and create necessary tables
    init_db()
    
    # Setup and execute the Tkinter application
    root = tk.Tk()
    app = SecureShieldApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
