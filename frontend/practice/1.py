class LoginWindow:
    def _init_(self, master):
        self.master = master
        self.master.title("Login Page")
        #################Adding frames to give modern look####################
        self.login_background_frame=ctk.CTkLabel(self.master)
        self.login_background_frame.pack(padx=100, pady=100)
        

        self.username_label = ctk.CTkLabel(self.login_background_frame, text="Username")
        self.username_label.grid(row=0, column=0, padx=10, pady=10)

        self.password_label = ctk.CTkLabel(self.login_background_frame, text="Password")
        self.password_label.grid(row=1, column=0, padx=10, pady=10)

        self.username_entry = ctk.CTkEntry(self.login_background_frame,placeholder_text="Enter your user name", placeholder_text_color="green")
        self.username_entry.grid(row=0, column=1, padx=10, pady=10)

        self.password_entry = ctk.CTkEntry(self.login_background_frame, show="*",placeholder_text="Enter your password", placeholder_text_color="green")
        self.password_entry.grid(row=1, column=1, padx=10, pady=10)

        self.user_type_label = ctk.CTkLabel(self.login_background_frame, text="User Type")
        self.user_type_label.grid(row=2, column=0, padx=10, pady=10)

        self.user_type_combo = ctk.CTkOptionMenu(self.login_background_frame, values=["student", "professor", "admin"])
        self.user_type_combo.grid(row=2, column=1, padx=10, pady=10)

        self.login_button = ctk.CTkButton(self.login_background_frame, text="Login", command=self.login)
        self.login_button.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        user_type = self.user_type_combo.get()
        ############################Authentication Code lies here################
        # Here you can replace this with actual authentication (e.g., a database or API)
        if self.authenticate(username, password, user_type):
            db_logics.login_query(username,password,user_type)
            self.master.destroy()  # Close the login window
            self.open_app(user_type)
        else:
            self.show_error_message()

    def authenticate(self, username, password, user_type):
        # Hardcoded authentication (change to your actual logic)
        return username == "user" and password == "password" and user_type in ["student", "professor", "admin", "staff"]

    def show_error_message(self):
        error_label = ctk.CTkLabel(self.login_background_frame, text="Invalid credentials, please try again", text_color="red")
        error_label.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

    def open_app(self, user_type):
        app = App(user_type)
        app.run()