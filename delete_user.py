import tkinter as tk
from tkinter import ttk, messagebox
import requests


class ModernEntry(tk.Frame):
    def __init__(self, parent, label_text, show=None):
        super().__init__(parent, bg="#F5E6E0")
        self.label = tk.Label(self, text=label_text, font=("Helvetica", 10), bg="#F5E6E0", fg="#666666")
        self.label.pack(anchor="w")
        
        self.entry = tk.Entry(self, font=("Helvetica", 12), bg="#f8f9fa", fg="#333333", relief="flat", show=show)
        self.entry.pack(fill="x", pady=(5, 0))
        
        self.border = tk.Frame(self, height=2, bg="#e0e0e0")
        self.border.pack(fill="x", pady=(2, 0))

    def get_value(self):
        return self.entry.get()

def create_delete_window(parent, token):
    delete_window = tk.Toplevel(parent)
    delete_window.title("Delete User")
    delete_window.geometry("600x400")
    delete_window.configure(bg="#F5E6E0")

    if parent:
        delete_window.transient(parent)
        delete_window.grab_set()

    # Main container
    main_frame = tk.Frame(delete_window, bg="#F5E6E0", padx=40, pady=30)
    main_frame.pack(fill="both", expand=True)

    # Title
    title_label = tk.Label(main_frame, text="Delete User", font=("Helvetica", 24, "bold"), 
                          bg="#F5E6E0", fg="#333333")
    title_label.pack(pady=(0, 30))

    # Search section
    search_frame = tk.Frame(main_frame, bg="#F5E6E0")
    search_frame.pack(fill="x", pady=(0, 20))

    roll_entry = ModernEntry(search_frame, "Enter Roll Number")
    roll_entry.pack(side="left", expand=True, padx=(0, 10))

    # Add Search button
    search_button = tk.Button(search_frame, text="Search", command=lambda: search_user(),
                            bg="#4CAF50", fg="white", font=("Helvetica", 12),
                            relief="flat", padx=20)
    search_button.pack(side="left")

    # Add details frame
    details_frame = tk.Frame(main_frame, bg="#F5E6E0")
    details_frame.pack(fill="x", pady=20)

    # Add Status label
    status_label = tk.Label(main_frame, text="", font=("Helvetica", 10), bg="#F5E6E0", fg="#666666")
    status_label.pack(pady=20)

    def search_user():
        roll_no = roll_entry.get_value().strip()
        if not roll_no:
            status_label.config(text="Please enter a roll number", fg="#f44336")
            return

        try:
            # Use the token passed from admin_panel
            response = requests.get(
                f"http://localhost:8080/api/users/student/details/{roll_no}",#use your own api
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
                    # Clear previous details
                    for widget in details_frame.winfo_children():
                        widget.destroy()
                    
                    # Display user details
                    details_label = tk.Label(details_frame, 
                                          text=f"Name: {user.get('name', '')}\n"
                                               f"Email: {user.get('email', '')}\n"
                                               f"Department: {user.get('department', '')}\n"
                                               f"Year of Passing: {user.get('yop', '')}",
                                          font=("Helvetica", 12), bg="#F5E6E0", fg="#333333", justify="left")
                    details_label.pack(anchor="w")
                    
                    status_label.config(text="User found successfully", fg="#4CAF50")
                except Exception as e:
                    print("Error displaying user details:", str(e))
                    status_label.config(text=f"Error displaying user details: {str(e)}", fg="#f44336")
            else:
                status_label.config(text=f"Error: {response.status_code} - {response.text}", fg="#f44336")

        except requests.exceptions.ConnectionError:
            status_label.config(text="Cannot connect to server. Is it running?", fg="#f44336")
        except Exception as e:
            status_label.config(text=f"Error: {str(e)}", fg="#f44336")

    def delete_user():
        roll_no = roll_entry.get_value().strip()
        if not roll_no:
            status_label.config(text="Please enter a roll number", fg="#f44336")
            return

        confirm = messagebox.askyesno("Confirm Deletion", 
                                    "Are you sure you want to delete this user?\nThis action cannot be undone.")
        if not confirm:
            return

        try:
            # Use the token passed from admin_panel
            response = requests.delete(
                f"http://localhost:8080/api/users/delete/{roll_no}",#use your own api
                headers={
                    'Authorization': f'Bearer {token}',
                    'Content-Type': 'application/json'
                }
            )

            if response.status_code == 200:
                messagebox.showinfo("Success", "User deleted successfully")
                delete_window.destroy()
            elif response.status_code == 404:
                status_label.config(text="User not found", fg="#f44336")
            elif response.status_code == 401:
                status_label.config(text="Authentication failed. Please login again", fg="#f44336")
            else:
                status_label.config(text=f"Error: {response.status_code}", fg="#f44336")

        except requests.exceptions.ConnectionError:
            status_label.config(text="Cannot connect to server. Is it running?", fg="#f44336")
        except Exception as e:
            status_label.config(text=f"Error: {str(e)}", fg="#f44336")

    # Buttons
    button_frame = tk.Frame(main_frame, bg="#F5E6E0")
    button_frame.pack(pady=20)

    delete_button = tk.Button(button_frame, text="Delete", command=delete_user,
                            bg="#f44336", fg="white", font=("Helvetica", 12),
                            relief="flat", padx=30)
    delete_button.pack(side="left", padx=10)

    cancel_button = tk.Button(button_frame, text="Cancel", command=delete_window.destroy,
                            bg="#666666", fg="white", font=("Helvetica", 12),
                            relief="flat", padx=30)
    cancel_button.pack(side="left", padx=10)

    return delete_window