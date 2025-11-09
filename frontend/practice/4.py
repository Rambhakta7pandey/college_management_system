import customtkinter as ctk
ctk.set_appearance_mode("light")  # Can be "dark" or "light"
ctk.set_default_color_theme("blue")  # Try "green" or "dark-blue" for variation

class Main_structure(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Modern UI - Student Portal")
        self.geometry("1000x600")
        self.configure(fg_color="#f7f9fc")

        self.home_tab = ctk.CTkTabview(self, segmented_button_selected_color="#007acc")
        self.home_tab.pack(fill="both", expand=True, padx=10, pady=10)

class Student(Main_structure):
    def __init__(self):
        super().__init__()
        self.create_buttons()

    def create_buttons(self):
        academic_tab = self.home_tab.add("Academic")
        exam_tab = self.home_tab.add("Examination")
        acc_tab = self.home_tab.add("Account")

        # --- ACADEMIC MENU ---
        acad_menu = self.create_menu_frame(academic_tab)
        self.acad_frames = {
            "Assignment": self.create_content_frame(academic_tab),
            "Routine": self.create_content_frame(academic_tab),
            "Library": self.create_content_frame(academic_tab),
            "Lecture Notes": self.create_content_frame(academic_tab),
            "Complain": self.create_content_frame(academic_tab),
            "Leave": self.create_content_frame(academic_tab),
            "Calendar": self.create_content_frame(academic_tab)
        }
        self.acad_loaders = {
            "Assignment": self.load_assignment_content,
            "Routine": self.load_routine_content,
            "Library": self.load_library_content,
            "Lecture Notes": self.load_notes_content,
            "Complain": self.load_complain_content,
            "Leave": self.load_leave_content,
            "Calendar": self.load_calendar_content
        }
        self.create_nav_buttons(acad_menu, self.acad_frames, self.acad_loaders, default="Assignment")

        # --- EXAM MENU ---
        exam_menu = self.create_menu_frame(exam_tab)
        self.exam_frames = {
            "Exam Routine": self.create_content_frame(exam_tab),
            "Result": self.create_content_frame(exam_tab),
            "Feedback": self.create_content_frame(exam_tab)
        }
        self.exam_loaders = {
            "Exam Routine": self.load_exam_routine_content,
            "Result": self.load_result_content,
            "Feedback": self.load_feedback_content
        }
        self.create_nav_buttons(exam_menu, self.exam_frames, self.exam_loaders, default="Exam Routine")

        # --- ACCOUNT MENU ---
        acc_menu = self.create_menu_frame(acc_tab)
        self.acc_frames = {
            "Bill Info": self.create_content_frame(acc_tab)
        }
        self.acc_loaders = {
            "Bill Info": self.load_bill_info_content
        }
        self.create_nav_buttons(acc_menu, self.acc_frames, self.acc_loaders, default="Bill Info")

    def create_menu_frame(self, parent):
        menu = ctk.CTkFrame(parent, fg_color="transparent")
        menu.pack(fill="x", pady=10, padx=10)
        return menu

    def create_content_frame(self, parent):
        frame = ctk.CTkFrame(parent, corner_radius=15, fg_color="white", border_width=1, border_color="#d0d0d0")
        return frame

    def clear_frame(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

    def show_only(self, frame_dict, show_key, loader_func):
        for frame in frame_dict.values():
            frame.pack_forget()
        frame_dict[show_key].pack(fill="both", expand=True, padx=20, pady=10)
        loader_func(frame_dict[show_key])

    def create_nav_buttons(self, menu, frames_dict, loader_dict, default):
        for idx, key in enumerate(frames_dict):
            btn = ctk.CTkButton(menu, text=key, width=130, height=32,
                                corner_radius=10,
                                fg_color="#e0e0e0",
                                hover_color="#007acc",
                                text_color="#333",
                                command=lambda k=key: self.show_only(frames_dict, k, loader_dict[k]))
            btn.grid(row=0, column=idx, padx=5, pady=5)
        self.show_only(frames_dict, default, loader_dict[default])

    # --- Content Loaders ---
    def load_assignment_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📘 Assignment", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="Submit Assignment", width=200).pack(pady=10)

    def load_routine_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="🗓️ Routine", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="Download Routine PDF").pack(pady=10)

    def load_library_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📚 Library", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkEntry(frame, placeholder_text="Search for books...").pack(pady=5)
        ctk.CTkButton(frame, text="Search").pack(pady=5)

    def load_notes_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📄 Lecture Notes", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="Download All Notes").pack(pady=10)

    def load_complain_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📝 Complain Box", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkTextbox(frame, width=500, height=100).pack(pady=10)
        ctk.CTkButton(frame, text="Submit Complain").pack(pady=5)

    def load_leave_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📆 Leave Application", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkEntry(frame, placeholder_text="Reason for leave").pack(pady=5)
        ctk.CTkButton(frame, text="Submit Request").pack(pady=10)

    def load_calendar_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📅 Academic Calendar", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="View Calendar PDF").pack(pady=10)

    def load_exam_routine_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📆 Exam Routine", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="View Schedule").pack(pady=10)

    def load_result_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📊 Results", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="Download Result").pack(pady=10)

    def load_feedback_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="💬 Feedback", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkTextbox(frame, width=500, height=100).pack(pady=10)
        ctk.CTkButton(frame, text="Send Feedback").pack(pady=5)

    def load_bill_info_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="💵 Bill Information", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="View Details").pack(pady=10)

if __name__ == "__main__":
    app = Student()
    app.mainloop()
