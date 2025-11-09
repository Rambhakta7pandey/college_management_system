import customtkinter as ctk

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class ExpenseDashboard(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Expense Dashboard")
        self.geometry("1300x800")
        self.configure(bg="#eaeaea")
        self.grid_columnconfigure((0, 1, 2), weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=220, fg_color="#121212", corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nswe")
        self.build_sidebar()

        # Main content
        self.main = ctk.CTkFrame(self, fg_color="#ffffff", corner_radius=20)
        self.main.grid(row=0, column=1, padx=10, pady=20, sticky="nsew")
        self.build_main_content()

        # Right panel
        self.right = ctk.CTkFrame(self, fg_color="#f9f9f9", corner_radius=20, width=280)
        self.right.grid(row=0, column=2, padx=(0, 20), pady=20, sticky="nsew")
        self.build_right_panel()

    def build_sidebar(self):
        ctk.CTkLabel(self.sidebar, text="Samantha", font=("Arial", 20, "bold"), text_color="white").pack(pady=(30, 5))
        ctk.CTkLabel(self.sidebar, text="samantha@email.com", font=("Arial", 12), text_color="gray").pack(pady=(0, 20))
        nav_items = ["Dashboard", "Expenses", "Wallets", "Summary", "Accounts", "Settings"]
        for item in nav_items:
            ctk.CTkButton(self.sidebar, text=item, fg_color="transparent", text_color="white",
                          hover_color="#1f1f1f", anchor="w").pack(fill="x", padx=20, pady=5)

    def build_main_content(self):
        ctk.CTkLabel(self.main, text="Expenses", font=("Arial", 24, "bold")).pack(anchor="nw", padx=20, pady=(20, 5))
        ctk.CTkLabel(self.main, text="01 - 25 March, 2020", font=("Arial", 12)).pack(anchor="nw", padx=20)

        chart = ctk.CTkFrame(self.main, fg_color="#d9eaff", height=80, corner_radius=10)
        chart.pack(fill="x", padx=20, pady=(10, 20))

        # Transactions
        today_label = ctk.CTkLabel(self.main, text="Today", font=("Arial", 16, "bold"))
        today_label.pack(anchor="nw", padx=20)

        for name, cost in [("Grocery", "-326.800"), ("Transportation", "-15.000"), ("Housing", "-185.750")]:
            frame = ctk.CTkFrame(self.main, fg_color="#f7f7f7", corner_radius=10)
            frame.pack(fill="x", padx=20, pady=5)
            ctk.CTkLabel(frame, text=name, font=("Arial", 14)).pack(side="left", padx=10)
            ctk.CTkLabel(frame, text=cost, font=("Arial", 14, "bold")).pack(side="right", padx=10)

    def build_right_panel(self):
        ctk.CTkLabel(self.right, text="Where your money go?", font=("Arial", 16, "bold")).pack(pady=20, padx=20, anchor="w")
        categories = {
            "Food and Drinks": 872400,
            "Shopping": 1378200,
            "Housing": 928500,
            "Transportation": 420700,
            "Vehicle": 520000
        }

        for name, value in categories.items():
            ctk.CTkLabel(self.right, text=f"{name}  {value:,}", font=("Arial", 12)).pack(anchor="w", padx=20, pady=(5, 0))
            ctk.CTkProgressBar(self.right, progress_color="#2ecc71").pack(padx=20, pady=(0, 10))
        
        # Tips box
        tip_frame = ctk.CTkFrame(self.right, corner_radius=10, fg_color="#ffffff", height=100)
        tip_frame.pack(fill="x", padx=20, pady=20)
        ctk.CTkLabel(tip_frame, text="Save more money", font=("Arial", 14, "bold")).pack(anchor="w", padx=10, pady=(10, 0))
        ctk.CTkLabel(tip_frame, text="Learn how to cut unnecessary expenses.", font=("Arial", 10)).pack(anchor="w", padx=10)
        ctk.CTkButton(tip_frame, text="VIEW TIPS", fg_color="#000000", text_color="white").pack(pady=10)

if __name__ == "__main__":
    app = ExpenseDashboard()
    app.mainloop()
