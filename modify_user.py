import tkinter as tk
from tkinter import ttk, messagebox
import requests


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

    def set_value(self, value):
        self.entry.delete(0, tk.END)
        self.entry.insert(0, str(value) if value is not None else '')

def create_modify_window(parent, token):
    modify_window = tk.Toplevel(parent)
    modify_window.title("Modify User")
    modify_window.geometry("1200x800")
    modify_window.configure(bg="#ffffff")

    if parent:
        modify_window.transient(parent)
        modify_window.grab_set()

    # Main container
    main_frame = tk.Frame(modify_window, bg="#ffffff", padx=40, pady=30)
    main_frame.pack(fill="both", expand=True)

    # Search section
    search_frame = tk.Frame(main_frame, bg="#ffffff")
    search_frame.pack(fill="x", pady=(0, 20))

    roll_entry = ModernEntry(search_frame, "Enter Roll Number")
    roll_entry.pack(side="left", expand=True, padx=(0, 10))

    # Fields dictionary to store all input fields
    fields = {}
    
    # Details section
    details_frame = tk.Frame(main_frame, bg="#ffffff")
    details_frame.pack(fill="both", expand=True)

    # Create two columns
    left_frame = tk.Frame(details_frame, bg="#ffffff")
    left_frame.pack(side="left", fill="both", expand=True, padx=(0, 20))

    right_frame = tk.Frame(details_frame, bg="#ffffff")
    right_frame.pack(side="right", fill="both", expand=True, padx=(20, 0))

    # Create input fields
    fields['name'] = ModernEntry(left_frame, "Full Name")
    fields['name'].pack(fill="x", pady=10)

    fields['email'] = ModernEntry(left_frame, "Email Address")
    fields['email'].pack(fill="x", pady=10)

    # Department dropdown
    dept_frame = tk.Frame(left_frame, bg="#ffffff")
    dept_frame.pack(fill="x", pady=10)
    dept_label = tk.Label(dept_frame, text="Department", font=("Helvetica", 10), bg="#ffffff", fg="#666666")
    dept_label.pack(anchor="w")
    dept_var = tk.StringVar(value="Select Department")
    fields['department'] = dept_var
    dept_options = ["Select Department", "COMPUTER SCIENCE AND ENGINEERING",  "ELECTRONICS & COMMUNICATION ENGINEERING", "ELECTRICAL ENGINEERING", "MEHANICAL ENGINEERING", "CIVIL ENGINEERING"]
    dept_menu = ttk.OptionMenu(dept_frame, dept_var, *dept_options)
    dept_menu.pack(fill="x", pady=(5, 0))

    # Year of Passing dropdown
    yop_frame = tk.Frame(right_frame, bg="#ffffff")
    yop_frame.pack(fill="x", pady=10)
    yop_label = tk.Label(yop_frame, text="Year of Passing", font=("Helvetica", 10), bg="#ffffff", fg="#666666")
    yop_label.pack(anchor="w")
    yop_var = tk.StringVar(value="Select Year")
    fields['yop'] = yop_var
    yop_options = ["Select Year", "2025", "2026", "2027", "2028"]
    yop_menu = ttk.OptionMenu(yop_frame, yop_var, *yop_options)
    yop_menu.pack(fill="x", pady=(5, 0))

    fields['password'] = ModernEntry(right_frame, "Password", show="*")
    fields['password'].pack(fill="x", pady=10)

    # Status label
    status_label = tk.Label(main_frame, text="", font=("Helvetica", 10), bg="#ffffff", fg="#666666")
    status_label.pack(pady=10)

    # Add this at the top level of create_modify_window function, after fields dictionary
    original_data = {}  # Store original user data
    
    def search_user():
        roll_no = roll_entry.get_value().strip()
        if not roll_no:
            status_label.config(text="Please enter a roll number", fg="#f44336")
            return
    
        try:    
            response = requests.get(
                f"http://localhost:8080/api/users/student/details/{roll_no}",##Use your own api
                headers={
                    'Authorization': f'Bearer {token}',
                    'Content-Type': 'application/json'
                }
            )
    
            if response.status_code == 401:
                status_label.config(text="Authentication failed. Please login again", fg="#f44336")
            elif response.status_code == 200:
                try:
                    user = response.json()
                    print("User data received:", user)
                    
                    # Store original data
                    original_data.clear()
                    original_data.update({
                        'name': user.get('name', ''),
                        'email': user.get('email', ''),
                        'department': user.get('department', ''),
                        'yop': user.get('yop', ''),
                        'password': user.get('password', '')
                    })
                    
                    # Update fields
                    fields['name'].set_value(user.get('name', ''))
                    fields['email'].set_value(user.get('email', ''))
                    fields['department'].set(user.get('department', 'Select Department'))
                    fields['yop'].set(str(user.get('yop', 'Select Year')))
                    fields['password'].set_value(user.get('password', ''))
                    status_label.config(text="User found successfully", fg="#4CAF50")
                except Exception as e:
                    print("Error setting fields:", str(e))
                    status_label.config(text=f"Error filling form fields: {str(e)}", fg="#f44336")
            else:
                status_label.config(text=f"Error: {response.status_code} - {response.text}", fg="#f44336")

        except requests.exceptions.ConnectionError:
            status_label.config(text="Cannot connect to server. Is it running?", fg="#f44336")
        except Exception as e:
            status_label.config(text=f"Error: {str(e)}", fg="#f44336")
    def update_user():
        roll_no = roll_entry.get_value().strip()
        if not roll_no:
            status_label.config(text="Please enter a roll number", fg="#f44336")
            return

        # Get current values
        current_values = {
            'name': fields['name'].get_value().strip(),
            'email': fields['email'].get_value().strip(),
            'department': fields['department'].get(),
            'yop': fields['yop'].get(),
            'password': fields['password'].get_value()
        }

        # Create update data with required fields
        update_data = {
            'userid': roll_no,
            'role': 'STUDENT'
        }

        # Add changed fields
        for field, current_value in current_values.items():
            original_value = original_data.get(field, '')
            if str(current_value) != str(original_value):
                if field == 'yop' and current_value != 'Select Year':
                    try:
                        update_data[field] = int(current_value)
                    except ValueError:
                        continue
                else:
                    update_data[field] = current_value

        print("Sending update data:", update_data)  # Debug print

        try:
            response = requests.put(
                f"http://localhost:8080/api/users/update/{roll_no}",##
                json=update_data,
                headers={
                    'Authorization': f'Bearer {token}',
                    'Content-Type': 'application/json'
                }
            )

            if response.status_code == 200:
                messagebox.showinfo("Success", "User details updated successfully")
                modify_window.destroy()
            else:
                print("Update failed:", response.text)
                status_label.config(text="Failed to update user", fg="#f44336")

        except Exception as e:
            print("Error during update:", str(e))
            status_label.config(text="Error connecting to server", fg="#f44336")

    # Buttons
    button_frame = tk.Frame(main_frame, bg="#ffffff")
    button_frame.pack(pady=20)

    search_button = tk.Button(search_frame, text="Search", command=search_user,
                            bg="#2196F3", fg="white", font=("Helvetica", 12),
                            relief="flat", padx=30)
    search_button.pack(side="right", pady=10)

    update_button = tk.Button(button_frame, text="Update", command=update_user,
                            bg="#4CAF50", fg="white", font=("Helvetica", 12),
                            relief="flat", padx=30)
    update_button.pack(side="left", padx=10)

    cancel_button = tk.Button(button_frame, text="Cancel", command=modify_window.destroy,
                            bg="#f44336", fg="white", font=("Helvetica", 12),
                            relief="flat", padx=30)
    cancel_button.pack(side="left", padx=10)

    return modify_window