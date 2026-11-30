import tkinter as tk
import subprocess
import sys
from pathlib import Path

#Define functions to open the merchant and student portals
def open_merchant_portal():
    folder = Path(__file__).resolve().parent
    subprocess.Popen([sys.executable, "merchant.py"], cwd=folder)
def open_student_portal():
    folder = Path(__file__).resolve().parent
    subprocess.Popen([sys.executable, "review.py"], cwd=folder)

#Create the main window
root = tk.Tk()
root.title("UTM Campus Eats")
root.geometry("400x300")

#Create three frames
home = tk.Frame(root)
student = tk.Frame(root)
merchant = tk.Frame(root)

for page in (home, student, merchant):
    page.place(relwidth=1, relheight=1)

#Add button to the home frame
tk.Label(home, text="Welcome to UTM Campus Eats!", font=("Helvetica", 16)).pack(pady=30)
tk.Button(home, text="Student Portal", width=20, command=open_student_portal).pack(pady=5)
tk.Button(home, text="Merchant Portal", width=20, command=open_merchant_portal).pack(pady=5)

home.tkraise()
root.mainloop()
