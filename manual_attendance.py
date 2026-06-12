import tkinter as tk
from tkinter import ttk, messagebox
import requests
from datetime import datetime

class ModernEntry(tk.Frame):
    def __init__(self, parent, label_text, show=None):
        super().__init__(parent, bg="#ffffff")
        self.label = tk.Label(self, text=label_text, font=("Helvetica", 10), bg="#ffffff", fg="#666666")
        self.label.pack(anchor="w")
        
        self.entry = tk.Entry(self, font=("Helvetica", 12), bg="#f8f9fa", fg="#333333", relief="flat", show=show)
        self.entry.pack(fill="x", pady=(5, 0))
        
        self.border = tk.Frame(self, height=2, bg="#e0e0e0")
        self.border.pack(fill="x", pady=(2, 0))

    def get_value(self):
        return self.entry.get()

def create_manual_attendance_window(parent, token):
    attendance_window = tk.Toplevel(parent)
    attendance_window.title("Manual Attendance")
    attendance_window.geometry("800x600")
    attendance_window.configure(bg="#ffffff")

    if parent:
        attendance_window.transient(parent)
        attendance_window.grab_set()

    # Main container
    main_frame = tk.Frame(attendance_window, bg="#ffffff", padx=40, pady=30)
    main_frame.pack(fill="both", expand=True)

    # Title
    title_label = tk.Label(main_frame, text="Manual Attendance Entry", 
                          font=("Helvetica", 24, "bold"), bg="#ffffff", fg="#333333")
    title_label.pack(pady=(0, 30))

    # Form frame
    form_frame = tk.Frame(main_frame, bg="#ffffff")
    form_frame.pack(fill="x", pady=20)

    # Roll Number entry
    roll_entry = ModernEntry(form_frame, "Enter Roll Number")
    roll_entry.pack(fill="x", pady=10)

    # Date entry (default to today)
    date_frame = tk.Frame(form_frame, bg="#ffffff")
    date_frame.pack(fill="x", pady=10)
    date_label = tk.Label(date_frame, text="Date", font=("Helvetica", 10), bg="#ffffff", fg="#666666")
    date_label.pack(anchor="w")
    
    current_date = datetime.now().strftime("%Y-%m-%d")
    date_var = tk.StringVar(value=current_date)
    date_entry = tk.Entry(date_frame, textvariable=date_var, font=("Helvetica", 12), bg="#f8f9fa")
    date_entry.pack(fill="x", pady=(5, 0))

    # Time entry (default to current time)
    time_frame = tk.Frame(form_frame, bg="#ffffff")
    time_frame.pack(fill="x", pady=10)
    time_label = tk.Label(time_frame, text="Time", font=("Helvetica", 10), bg="#ffffff", fg="#666666")
    time_label.pack(anchor="w")
    
    current_time = datetime.now().strftime("%H:%M")
    time_var = tk.StringVar(value=current_time)
    time_entry = tk.Entry(time_frame, textvariable=time_var, font=("Helvetica", 12), bg="#f8f9fa")
    time_entry.pack(fill="x", pady=(5, 0))

    # Status dropdown
    status_frame = tk.Frame(form_frame, bg="#ffffff")
    status_frame.pack(fill="x", pady=10)
    status_label = tk.Label(status_frame, text="Status", font=("Helvetica", 10), bg="#ffffff", fg="#666666")
    status_label.pack(anchor="w")
    
    status_var = tk.StringVar(value="PRESENT")
    status_options = ["PRESENT", "ABSENT"]
    status_menu = ttk.OptionMenu(status_frame, status_var, *status_options)
    status_menu.pack(fill="x", pady=(5, 0))

    # Status message
    status_message = tk.Label(main_frame, text="", font=("Helvetica", 10), bg="#ffffff")
    status_message.pack(pady=10)

    def submit_attendance():
        try:
            attendance_data = {
                "rollNo": roll_entry.get_value().strip(),
                "date": date_var.get(),
                "time": time_var.get(),
                "status": status_var.get()
            }

            response = requests.post(
                "http://localhost:8080/api/attendance/manual",
                json=attendance_data,
                headers={
                    'Authorization': f'Bearer {token}',
                    'Content-Type': 'application/json'
                }
            )

            if response.status_code == 200:
                messagebox.showinfo("Success", "Attendance recorded successfully")
                roll_entry.entry.delete(0, tk.END)  # Clear roll number field
                status_message.config(text="Attendance recorded successfully", fg="#4CAF50")
            else:
                status_message.config(text=f"Error: {response.text}", fg="#f44336")

        except Exception as e:
            status_message.config(text=f"Error: {str(e)}", fg="#f44336")

    # Submit button
    submit_btn = tk.Button(main_frame, text="Submit Attendance", command=submit_attendance,
                          bg="#2196F3", fg="white", font=("Helvetica", 12),
                          relief="flat", padx=30, pady=10)
    submit_btn.pack(pady=20)

    return attendance_window