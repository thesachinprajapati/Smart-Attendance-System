import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
# from login import get_token  # Uncomment this if you're using actual token logic


class SignInWindow:
    def __init__(self, parent=None):
        if parent:
            self.root = tk.Toplevel(parent)
            self.root.transient(parent)
            self.root.grab_set()
        else:
            self.root = tk.Tk()

        self.root.title("Sign in")
        self.root.geometry("900x600")
        self.root.resizable(False, False)
        self.root.configure(bg="white")

        # Center window
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - 900) // 2
        y = (screen_height - 600) // 2
        self.root.geometry(f"900x600+{x}+{y}")

        # Main container
        main_frame = tk.Frame(self.root, bg="white")
        main_frame.pack(expand=True, fill="both", padx=40, pady=20)

        # Left side with illustration
        left_frame = tk.Frame(main_frame, bg="white")
        left_frame.pack(side="left", fill="both", expand=True)

        # Load illustration
        try:
            image_path = os.path.join(os.path.dirname(__file__), "login.png")
            img = Image.open(image_path)
            img = img.resize((400, 400))
            self.photo = ImageTk.PhotoImage(img)
            img_label = tk.Label(left_frame, image=self.photo, bg="white")
            img_label.pack(pady=50)
        except Exception as e:
            print(f"Image load error: {e}")
            tk.Label(left_frame, text="Illustration", font=("Arial", 24), bg="white").pack(pady=50)

        # Right side with form
        right_frame = tk.Frame(main_frame, bg="white")
        right_frame.pack(side="right", fill="both", expand=True, padx=(40, 0))

        # Sign in title
        tk.Label(right_frame, text="Sign in", font=("Arial", 32), bg="white", fg="#2196F3").pack(pady=(50, 40))

        # Username field
        tk.Label(right_frame, text="Username", font=("Arial", 12), bg="white").pack(anchor="w")
        self.username_entry = tk.Entry(right_frame, font=("Arial", 12), bg="#F0F0F0", relief="flat")
        self.username_entry.pack(fill="x", pady=(5, 20))

        # Password field
        tk.Label(right_frame, text="Password", font=("Arial", 12), bg="white").pack(anchor="w")
        self.password_entry = tk.Entry(right_frame, font=("Arial", 12), bg="#F0F0F0", relief="flat", show="•")
        self.password_entry.pack(fill="x", pady=(5, 30))

        # Sign in button
        sign_in_btn = tk.Button(right_frame, text="Sign in", command=self.sign_in,
                                font=("Arial", 12, "bold"), bg="#2196F3", fg="white",
                                relief="flat", padx=40, pady=10)
        sign_in_btn.pack(pady=10)

        # Sign up link
        bottom_frame = tk.Frame(right_frame, bg="white")
        bottom_frame.pack(pady=20)
        tk.Label(bottom_frame, text="Don't have an account?", bg="white", font=("Arial", 10)).pack(side="left")
        signup_link = tk.Label(bottom_frame, text="Sign up", fg="#2196F3", bg="white",
                               font=("Arial", 10, "bold"), cursor="hand2")
        signup_link.pack(side="left", padx=5)
          # ✅ Bind Enter key to sign_in
        self.root.bind("<Return>", lambda event: self.sign_in())

    def sign_in(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showwarning("Error", "Please enter both username and password")
        else:
            # Replace this logic with real token authentication if needed
            # token = get_token(username, password)
            token = username == "sachin" and password == "00000000"
            if token:
                self.root.destroy()
                from admin_panel import create_admin_panel
                create_admin_panel(token)  # Pass token if needed
            else:
                messagebox.showerror("Error", "Authentication failed")

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = SignInWindow()
    app.run()
