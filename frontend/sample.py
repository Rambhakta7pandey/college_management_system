import customtkinter as ctk

ctk.set_appearance_mode("light")  # "dark" or "light"
ctk.set_default_color_theme("blue")  # Or "green", "dark-blue", etc.

class CollegeManagementApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("College Management System")
        self.geometry("900x600")
        self.resizable(True, True)

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=200)
        self.sidebar.pack(side="left", fill="y")

        self.logo = ctk.CTkLabel(self.sidebar, text="College\nManagement", font=ctk.CTkFont(size=18, weight="bold"))
        self.logo.pack(pady=20)

        # Button -> Frame mapping
        self.frames = {}
        self.buttons = {
            "Dashboard": self.show_dashboard,
            "Profile": self.show_profile,
            "Courses": self.show_courses,
            "Timetable": self.show_timetable,
            "Attendance": self.show_attendance,
            "Exams": self.show_exams,
            "Messages": self.show_messages,
            "Logout": self.logout
        }

        for name, command in self.buttons.items():
            btn = ctk.CTkButton(self.sidebar, text=name, command=command)
            btn.pack(pady=5, fill="x", padx=10)

        # Main content area
        self.main_area = ctk.CTkFrame(self)
        self.main_area.pack(expand=True, fill="both")

        # Initialize frames
        self.init_frames()
        self.show_dashboard()

    def init_frames(self):
        self.frames["Dashboard"] = self.create_frame("Welcome to your Dashboard")
        self.frames["Profile"] = self.create_frame("Your Profile Info")
        self.frames["Courses"] = self.create_frame("Course List")
        self.frames["Timetable"] = self.create_frame("Timetable View")
        self.frames["Attendance"] = self.create_frame("Attendance Records")
        self.frames["Exams"] = self.create_frame("Exam Results")
        self.frames["Messages"] = self.create_frame("Messages & Notifications")

    def create_frame(self, label_text):
        frame = ctk.CTkFrame(self.main_area)
        label = ctk.CTkLabel(frame, text=label_text, font=ctk.CTkFont(size=20))
        label.pack(pady=20)
        return frame

    def show_frame(self, name):
        for frame in self.frames.values():
            frame.pack_forget()
        self.frames[name].pack(expand=True, fill="both")

    def show_dashboard(self): self.show_frame("Dashboard")
    def show_profile(self): self.show_frame("Profile")
    def show_courses(self): self.show_frame("Courses")
    def show_timetable(self): self.show_frame("Timetable")
    def show_attendance(self): self.show_frame("Attendance")
    def show_exams(self): self.show_frame("Exams")
    def show_messages(self): self.show_frame("Messages")
    def logout(self):
        self.destroy()

if __name__ == "__main__":
    app = CollegeManagementApp()
    app.mainloop()
