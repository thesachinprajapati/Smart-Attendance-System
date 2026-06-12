import tkinter as tk
from tkinter import ttk
import requests
from datetime import datetime

def create_attendance_window(parent, token):
    attendance_window = tk.Toplevel(parent)
    attendance_window.title("Attendance Records")
    attendance_window.geometry("1000x600")
    attendance_window.configure(bg="#ffffff")

    # Main container
    main_frame = tk.Frame(attendance_window, bg="#ffffff", padx=20, pady=20)
    main_frame.pack(fill="both", expand=True)

    # Search frame
    search_frame = tk.Frame(main_frame, bg="#ffffff")
    search_frame.pack(fill="x", pady=(0, 20))

    # Date picker
    date_label = tk.Label(search_frame, text="Select Date:", bg="#ffffff")
    date_label.pack(side="left", padx=(0, 10))
    
    date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
    date_entry = tk.Entry(search_frame, textvariable=date_var)
    date_entry.pack(side="left", padx=(0, 20))

    # Create Treeview
    tree_frame = tk.Frame(main_frame)
    tree_frame.pack(fill="both", expand=True)

    tree = ttk.Treeview(tree_frame, columns=("Roll No", "Name", "Time", "Status"), show="headings")
    tree.heading("Roll No", text="Roll No")
    tree.heading("Name", text="Name")
    tree.heading("Time", text="Time")
    tree.heading("Status", text="Status")

    # Add scrollbar
    scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
    scrollbar.pack(side="right", fill="y")
    tree.configure(yscrollcommand=scrollbar.set)
    tree.pack(fill="both", expand=True)

    def fetch_attendance():
        tree.delete(*tree.get_children())  # Clear existing items
        try:
            date = date_var.get()
            response = requests.get(
                f"http://localhost:8080/api/attendance/records/{date}",#use your own api
                headers={
                    'Authorization': f'Bearer {token}',
                    'Content-Type': 'application/json'
                }
            )

            if response.status_code == 200:
                records = response.json()
                for record in records:
                    tree.insert("", "end", values=(
                        record.get("rollNo", ""),
                        record.get("name", ""),
                        record.get("time", ""),
                        record.get("status", "")
                    ))
            else:
                print(f"Error fetching attendance: {response.text}")

        except Exception as e:
            print(f"Error: {str(e)}")

    # Fetch button
    fetch_btn = tk.Button(search_frame, text="Fetch Records", command=fetch_attendance,
                         bg="#2196F3", fg="white", font=("Helvetica", 10),
                         relief="flat", padx=20)
    fetch_btn.pack(side="left")

    return attendance_window