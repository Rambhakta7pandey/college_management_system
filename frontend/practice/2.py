import customtkinter as ctk
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class Main_structure(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Dynamic Frame Display")
        self.geometry("1000x600")

        self.home_tab = ctk.CTkTabview(self)
        self.home_tab.pack(fill="both", expand=True)

class Student(Main_structure):
    def __init__(self):
        super().__init__()
        self.create_buttons()

    def create_buttons(self):
        academic_tab = self.home_tab.add("Academic")
        exam_tab = self.home_tab.add("Examination")
        acc_tab = self.home_tab.add("Account")

        # --- ACADEMIC ---
        acad_menu = ctk.CTkFrame(academic_tab)
        acad_menu.pack(fill="both", pady=5)
        # --- EXAMINATION ---
        exam_menu = ctk.CTkFrame(exam_tab)
        exam_menu.pack(fill="x", pady=5)
           # --- ACCOUNT ---
        acc_menu = ctk.CTkFrame(acc_tab)
        acc_menu.pack(fill="x", pady=5)
        #### dictionary {key:value pair}
        self.acad_frames = {
            "Assignment": self.create_content_frame(academic_tab, "Assignment Content Frame"),
            "Routine": self.create_content_frame(academic_tab, "Routine Frame"),
            "Library": self.create_content_frame(academic_tab, "Library Frame"),
            "Lecture Notes": self.create_content_frame(academic_tab, "Lecture Notes Frame"),
            "Complain": self.create_content_frame(academic_tab, "Complain Frame"),
            "Leave": self.create_content_frame(academic_tab, "Leave Frame"),
            "Calendar": self.create_content_frame(academic_tab, "Calendar Frame")
        }

        for idx, key in enumerate(self.acad_frames.keys()):
            btn = ctk.CTkButton(acad_menu, text=key,
                                command=lambda k=key: self.show_only(self.acad_frames, k))
            btn.grid(row=0, column=idx, padx=3, pady=5)

        self.show_only(self.acad_frames, "Assignment")

      

        self.exam_frames = {
            "Exam Routine": self.create_content_frame(exam_tab, "Exam Routine Frame"),
            "Result": self.create_content_frame(exam_tab, "Result Frame"),
            "Feedback": self.create_content_frame(exam_tab, "Feedback Frame")
        }

        for idx, key in enumerate(self.exam_frames.keys()):
            btn = ctk.CTkButton(exam_menu, text=key,
                                command=lambda k=key: self.show_only(self.exam_frames, k))
            btn.grid(row=0, column=idx, padx=3, pady=5)

        self.show_only(self.exam_frames, "Exam Routine")

     

        self.acc_frames = {
            "Bill Info": self.create_content_frame(acc_tab, "Bill Information Frame")
        }

        for idx, key in enumerate(self.acc_frames.keys()):
            btn = ctk.CTkButton(acc_menu, text=key,
                                command=lambda k=key: self.show_only(self.acc_frames, k))
            btn.grid(row=0, column=idx, padx=3, pady=5)

        self.show_only(self.acc_frames, "Bill Info")

    def create_content_frame(self, parent, label_text):
        frame = ctk.CTkFrame(parent, corner_radius=10,fg_color="blue")
        label = ctk.CTkLabel(frame, text=label_text, font=("Helvetica", 18))
        label.pack(pady=20)
        return frame

    def show_only(self, frame_dict, show_key):
        for key, frame in frame_dict.items():
            frame.pack_forget()
        frame_dict[show_key].pack(fill="both", expand=True, padx=10, pady=10)


if __name__ == "__main__":
    app = Student()
    app.mainloop()
