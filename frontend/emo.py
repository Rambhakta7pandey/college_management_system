from tkinter import *
import customtkinter as ctk
from PIL import Image,ImageTk
import db_connect
import db_logics
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")
class Main_structure:
    def __init__(self, master):
        self.master = master
        
        #######################App Structure##################################################
        # top frame
        self.topframe = ctk.CTkFrame(self.master)
        self.topframe.grid(row=0, column=0, columnspan=2, sticky="ew", padx=10, pady=10)

        # creating frames for each main buttons
        # menu frame
        self.menuframe = ctk.CTkScrollableFrame(self.master,corner_radius=50)
        self.menuframe.grid(row=0, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)
        self.home_tab=ctk.CTkTabview(self.menuframe,
                    corner_radius=50,
                    segmented_button_selected_color="#007acc",
                    anchor=CENTER)
        self.home_tab.pack(padx=5,pady=10,fill="both",expand=True)
        # notice frame
        self.noticeframe = ctk.CTkScrollableFrame(self.master,corner_radius=50)
        self.noticeframe.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)
        
        # library frame
        self.libraryframe = ctk.CTkScrollableFrame(self.master,corner_radius=50)
        self.libraryframe.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)
        
        #analysis frame
        self.analysisframe = ctk.CTkScrollableFrame(self.master,corner_radius=50)
        self.analysisframe.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)
        # profile frame
        self.profileframe = ctk.CTkScrollableFrame(self.master,corner_radius=50)
        self.profileframe.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)
        
        # settings frame
        self.settingsframe = ctk.CTkScrollableFrame(self.master,corner_radius=50)
        self.settingsframe.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)

        # profile menu frames
        self.pr1 = ctk.CTkFrame(self.profileframe,corner_radius=50)
        self.pr1.grid(pady=20, padx=450, row=450, column=0, rowspan=2, sticky="ns")
        

        self.homeicon = ctk.CTkImage(Image.open('images/home.png'))
        self.home_button = ctk.CTkButton(self.topframe, text="Home", corner_radius=50,
                                          command=lambda: self.show_frame(self.menuframe),fg_color="transparent",text_color="#A9A9A9")
        self.home_button.configure(image=self.homeicon, compound=LEFT, font=("Helvetica", 30,"bold","italic"))
        self.home_button.grid(row=0, column=0, padx=30)  # Use grid for positioning
        # notice Menu
        self.noticeicon = ctk.CTkImage(Image.open("images/notice.png"))
        self.notice_button = ctk.CTkButton(self.topframe, text="Notice", corner_radius=50,
                                            command=lambda: self.show_frame(self.noticeframe),fg_color="transparent",text_color="#A9A9A9")
        self.notice_button.configure(image=self.noticeicon, compound=LEFT, font=("Helvetica", 30,"bold","italic"))
        self.notice_button.grid(row=0, column=1, padx=30)  # Use grid for positioning
        # library menu
        self.libraryicon = ctk.CTkImage(Image.open("images/library.png"))
        self.library_button = ctk.CTkButton(self.topframe, text="Library", corner_radius=50,
                                          command=lambda: self.show_frame(self.libraryframe),fg_color="transparent",text_color="#A9A9A9")
        self.library_button.configure(image=self.libraryicon, compound=LEFT, font=("Helvetica", 30,"bold","italic"))
        self.library_button.grid(row=0, column=2, padx=30)  # Use grid for positioning
        #analysis menu
        self.analysisicon = ctk.CTkImage(Image.open("images/library.png"))
        self.analysis_button = ctk.CTkButton(self.topframe, text="Analysis", corner_radius=50,
                                          command=lambda: self.show_frame(self.analysisframe),fg_color="transparent",text_color="#A9A9A9")
        self.analysis_button.configure(image=self.analysisicon, compound=LEFT, font=("Helvetica", 30,"bold","italic"))
        self.analysis_button.grid(row=0, column=3, padx=30)  # Use grid for positioning
        # profile
        self.profileicon = ctk.CTkImage(Image.open("images/profile.png"))
        self.profile_button = ctk.CTkButton(self.topframe, text="Profile", corner_radius=50,
                                             command=lambda: self.show_frame(self.profileframe),fg_color="transparent",text_color="#A9A9A9")
        self.profile_button.configure(image=self.profileicon, compound=LEFT, font=("Helvetica", 30,"bold","italic"))
        self.profile_button.grid(row=0, column=4, padx=30, sticky="ew") 
        # settings
        self.settingicon = ctk.CTkImage(Image.open("images/settings.png"))
        self.setting_button = ctk.CTkButton(self.topframe, text="Setting", corner_radius=50,
                                             command=lambda: self.show_frame(self.settingsframe),fg_color="transparent",text_color="#A9A9A9")
        self.setting_button.configure(image=self.settingicon, compound=LEFT, font=("Helvetica", 30,"bold","italic"))
        self.setting_button.grid(row=0, column=5, padx=30, sticky="ew") 


        # Dynamically resizing: make grid rows and columns resizable
        self.master.grid_rowconfigure(0, weight=0)  # Top frame doesn't need to grow
        self.master.grid_columnconfigure(0, weight=0)  # Left column doesn't grow
        self.master.grid_rowconfigure(1, weight=1)  # Right and center frames grow
        self.master.grid_columnconfigure(1, weight=1)  # Center frame grows

        ################# notice frame buttons and features default########################################
        notice_image=ctk.CTkImage(light_image=Image.open('images/nn.png'),
                    dark_image=Image.open('images/nn.png'),
                size=(600,700))
        notice_label=ctk.CTkLabel(self.noticeframe,text="",image=notice_image)
        notice_label.pack(pady=10)

        ############################## Profile buttonsdefaults #############################################
        #frame 1 Buttons
        ###########These will be inherited by users and accessed according to need
        self.view_profile=ctk.CTkButton(self.pr1,text="View Profile",
                                         font=("Helvetica",20), corner_radius=50)
        self.view_profile.pack(padx=30,pady=20)
        self.change_pass=ctk.CTkButton(self.pr1,text="Change Password",
                                         font=("Helvetica",20), corner_radius=50)
        self.change_pass.pack(padx=30,pady=20)
        self.poli_cy=ctk.CTkButton(self.pr1,text="Privacy Policy",
                                         font=("Helvetica",20), corner_radius=50)
        self.poli_cy.pack(padx=30,pady=20)
        self.log_out=ctk.CTkButton(self.pr1,text="Log Out",
                                         font=("Helvetica",20), corner_radius=50)
        self.log_out.pack(padx=30,pady=20)

        ######################## settings butons#################################
        self.dark_theme=ctk.CTkButton(self.settingsframe,text="Change Theme",
                                         font=("Helvetica",20), corner_radius=50,
                                         command=self.light_dark)
        self.dark_theme.pack(padx=30,pady=20)
        self.follow_us=ctk.CTkButton(self.settingsframe,text="Follow US",
                                         font=("Helvetica",20), corner_radius=50)
        self.follow_us.pack(padx=30,pady=20)
        self.terms=ctk.CTkButton(self.settingsframe,text="Terms and Conditions",
                                         font=("Helvetica",20), corner_radius=50)
        self.terms.pack(padx=30,pady=20)

        # Hide all frames initially
        self.hide_all_frames()
        # Show the default frame (Home)
        self.show_frame(self.menuframe)
    mode="light"
    def light_dark(self):
        global mode
        if  mode=="light":
            ctk.set_appearance_mode("light")
            mode="dark"
        else:
            ctk.set_appearance_mode("dark")
            mode="light"

    def show_frame(self, frame):
        """Hide all frames and show the requested one."""
        self.hide_all_frames()
        frame.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)  # Ensure the frame is shown

    def hide_all_frames(self):
        """Hide all frames by calling grid_forget."""
        self.menuframe.grid_forget()
        self.noticeframe.grid_forget()
        self.libraryframe.grid_forget()
        self.analysisframe.grid_forget()
        self.profileframe.grid_forget()
        self.settingsframe.grid_forget()
    def create_buttons(self):
        raise NotImplementedError("Subclasses should implement this method.")
    def all_seeying_calender(self):
        pass

##########################################Login Window#####################################
# Login Window Class
class LoginWindow:
    def __init__(self, master):
        self.master = master
        self.master.title("Login Page")
        self.master.geometry("800x500")
        ctk.set_appearance_mode("light")

        self.main_frame = ctk.CTkFrame(master)
        self.main_frame.pack(fill="both", expand=True)

        # Left Panel
        self.left_panel = ctk.CTkFrame(self.main_frame, width=400, fg_color="#32aaff")
        self.left_panel.pack(side="left", fill="both", expand=True)

        ctk.CTkLabel(self.left_panel, text="HWIC", font=("Arial", 28, "bold"), text_color="white").place(relx=0.1, rely=0.1)
        ctk.CTkLabel(self.left_panel, text="Welcome to \n HWIC", font=("Arial", 26, "bold"), text_color="white").place(relx=0.1, rely=0.3)
        ctk.CTkLabel(self.left_panel,
                     text="Please Login using your username and passowrd\n Sign-in by clicking New User?Sign-up ",
                     wraplength=300, font=("Arial", 12,"bold","italic"), text_color="white").place(relx=0.1, rely=0.5)

        # Right Panel
        self.right_panel = ctk.CTkFrame(self.main_frame, width=400)
        self.right_panel.pack(side="right", fill="both", expand=True)

        ctk.CTkLabel(self.right_panel, text="Login", font=("Arial", 22, "bold")).place(relx=0.3, rely=0.1)
        ctk.CTkLabel(self.right_panel, text="Login to get amazing discounts and offers only for you.", font=("Arial", 12)).place(relx=0.1, rely=0.18)

        self.username_entry = ctk.CTkEntry(self.right_panel, placeholder_text="User Name")
        self.username_entry.place(relx=0.1, rely=0.3, relwidth=0.8)

        self.password_entry = ctk.CTkEntry(self.right_panel, placeholder_text="Password", show="*")
        self.password_entry.place(relx=0.1, rely=0.4, relwidth=0.8)
        
        self.user_type_entry = ctk.CTkComboBox(self.right_panel,values=["student", "professor", "admin"])
        self.user_type_entry.place(relx=0.1, rely=0.5, relwidth=0.8)

        self.remember_me = ctk.CTkCheckBox(self.right_panel, text="Remember me")
        self.remember_me.place(relx=0.1, rely=0.6)

        ctk.CTkButton(self.right_panel, text="LOGIN", command=self.login).place(relx=0.1, rely=0.7, relwidth=0.8)

        signup_label = ctk.CTkLabel(self.right_panel, text="New User? Sign-up", text_color="blue", cursor="hand2")
        signup_label.place(relx=0.1, rely=0.8)
        signup_label.bind("<Button-1>", lambda e: self.open_signup_window())

        ctk.CTkLabel(self.right_panel, text="Forgot your password?", text_color="gray", font=("Arial", 10)).place(relx=0.6, rely=0.9)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        user_type = self.user_type_entry.get()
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

    def open_signup_window(self):
        top = ctk.CTkToplevel(self.master)
        SignupWindow(top)
    def open_app(self, user_type):
        app = App(user_type)
        app.run()


class SignupWindow:
    def __init__(self, master):
        self.master = master
        self.master.title("Signup")
        self.master.geometry("400x450")


        ctk.CTkLabel(master, text="Create an Account", font=("Arial", 20, "bold")).pack(pady=20)

        self.fullname_entry = ctk.CTkEntry(master, placeholder_text="Full Name,",corner_radius=50)
        self.fullname_entry.pack(pady=10, fill="x", padx=40)

        self.username_entry = ctk.CTkEntry(master, placeholder_text="Username",corner_radius=50)
        self.username_entry.pack(pady=10, fill="x", padx=40)

        self.password_entry = ctk.CTkEntry(master, placeholder_text="Password", show="*",corner_radius=50)
        self.password_entry.pack(pady=10, fill="x", padx=40)

        self.confirm_password_entry = ctk.CTkEntry(master, placeholder_text="Confirm Password", show="*",corner_radius=50)
        self.confirm_password_entry.pack(pady=10, fill="x", padx=40)

        self.user_type_combo = ctk.CTkOptionMenu(master, values=["student", "professor", "admin"],corner_radius=50)
        self.user_type_combo.set("Select Role")
        self.user_type_combo.pack(pady=10)

        ctk.CTkButton(master, text="Sign Up", command=self.signup,corner_radius=50).pack(pady=20)

        self.message_label = ctk.CTkLabel(master, text="")
        self.message_label.pack()

    def signup(self):
        fullname = self.fullname_entry.get()
        username = self.username_entry.get()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()
        user_type = self.user_type_combo.get()

        if not all([fullname, username, password, confirm_password]) or user_type == "Select Role":
            self.message_label.configure(text="Please fill in all fields.", text_color="red")
        elif password != confirm_password:
            self.message_label.configure(text="Passwords do not match.", text_color="red")
        else:
            # Add actual user registration logic here
            print(f"User registered: {username} ({user_type})")
            self.message_label.configure(text="Account created successfully!", text_color="green")


##################################################Student Menu Option###################################
class Student(Main_structure):
  
    def create_buttons(self):
        academic_tab = self.home_tab.add("Academic")
        exam_tab = self.home_tab.add("Examination")
        acc_tab = self.home_tab.add("Account")

        # --- Tabs to show contents --
        acad_menu = self.create_menu_frame(academic_tab)
        exam_menu = self.create_menu_frame(exam_tab)
        acc_menu = self.create_menu_frame(acc_tab)

        # --- Frames and Loaders ---
        self.acad_frames = {
            "Assignment": self.create_content_frame(academic_tab),
            "Routine": self.create_content_frame(academic_tab),
            "Lecture Notes": self.create_content_frame(academic_tab),
            "Complain": self.create_content_frame(academic_tab),
            "Leave": self.create_content_frame(academic_tab),
            "Calendar": self.create_content_frame(academic_tab)
        }
        self.acad_loaders = {
            "Assignment": self.load_assignment_content,
            "Routine": self.load_routine_content,
            "Lecture Notes": self.load_notes_content,
            "Complain": self.load_complain_content,
            "Leave": self.load_leave_content,
            "Calendar": self.load_calendar_content
        }
        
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
        
        self.acc_frames = {
            "Bill Info": self.create_content_frame(acc_tab)
        }
        self.acc_loaders = {
            "Bill Info": self.load_bill_info_content
        }
        
        # --- Function call to make navigation buttons ---
        self.create_nav_buttons(acad_menu, self.acad_frames, self.acad_loaders, default="Assignment")
        self.create_nav_buttons(exam_menu, self.exam_frames, self.exam_loaders, default="Exam Routine")
        self.create_nav_buttons(acc_menu, self.acc_frames, self.acc_loaders, default="Bill Info")

        # -- calling library menu function
        self.library_menu_function(self.libraryframe) # passing main frame as variable

    # creates  menu frames 
    def create_menu_frame(self, parent):
        menu = ctk.CTkFrame(parent, fg_color="transparent",corner_radius=50)
        menu.pack(fill="both", pady=10, padx=10)
        return menu

    # create content frames
    def create_content_frame(self, parent):
        frame = ctk.CTkFrame(parent, corner_radius=50,fg_color="transparent", border_width=5, border_color="#d0d0d0",)
        return frame

    # deletes frames content
    def clear_frame(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()
    
    # shows only the semected frame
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
                                text_color="#333",anchor=CENTER,
                                command=lambda k=key: self.show_only(frames_dict, k, loader_dict[k]))
            btn.grid(row=0, column=idx, padx=5, pady=5)
        self.show_only(frames_dict, default, loader_dict[default])

    # --- Content Loaders ---
    def load_assignment_content(self, frame):
        self.clear_frame(frame)
        

    def load_routine_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="🗓️ Routine", font=("Helvetica", 20, "bold")).pack(pady=15)
        student_routune=ctk.CTkButton(frame, text="Download Routine PDF")
        student_routune.pack(pady=10)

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
    
    # library  menus
    def library_menu_function(self, frame):
        self.clear_frame(frame)
        # Title label
        title_label = ctk.CTkLabel(frame, text="📚 Library Menu", font=("Helvetica", 24, "bold"))
        title_label.grid(row=0, column=0, columnspan=4, pady=(20, 10))

        # Borrow Frame
        borrow_frame = ctk.CTkFrame(frame,corner_radius=20,fg_color="transparent",border_width=5,border_color="#cccccc")
        borrow_frame.grid(row=1, column=0, padx=20, pady=20, sticky="nsew")

        borrow_label = ctk.CTkLabel(borrow_frame, text="Borrow Book", font=("Helvetica", 18))
        borrow_label.pack(padx=20, pady=20)

        borrow_button = ctk.CTkButton(borrow_frame, text="Open Borrow Menu", corner_radius=10)
        borrow_button.pack(pady=(10, 20))

        # All Tasks Frame
        all_task_frame = ctk.CTkFrame(frame,corner_radius=20,fg_color="transparent",border_width=5,border_color="#cccccc")
        all_task_frame.grid(row=1, column=1, padx=20, pady=20,sticky="nsew")

        task_label = ctk.CTkLabel(all_task_frame, text="Detail Pannel", font=("Helvetica", 18))
        task_label.pack(padx=20, pady=20)

        # Example Buttons
        task_buttons = ["Search Book", "Return Book", "Manage Inventory", "User Accounts"]
        for task in task_buttons:
            btn = ctk.CTkButton(all_task_frame, text=task, corner_radius=10)
            btn.pack(pady=5, padx=10)

        # Configure grid weights for responsiveness
        frame.grid_rowconfigure(1, weight=1)
        frame.grid_columnconfigure((0, 1, 2, 3), weight=1)


##################################Professor Menu Options################
##################################################Student Menu Option###################################
class Professor(Main_structure):
  
    def create_buttons(self):
        academic_tab = self.home_tab.add("Academic")
        exam_tab = self.home_tab.add("Examination")
        attendance_tab=self.home_tab.add("Attendande")

        # --- Tabs to show contents --
        acad_menu = self.create_menu_frame(academic_tab)
        exam_menu = self.create_menu_frame(exam_tab)
        attendance_menu=self.create_menu_frame(attendance_tab)

        # --- Frames and Loaders ---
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
        
        self.exam_frames = {
            "Exam Routine": self.create_content_frame(exam_tab),
            "Question Paper": self.create_content_frame(exam_tab),
            "Subject Grading": self.create_content_frame(exam_tab)
        }
        self.exam_loaders = {
            "Exam Routine": self.load_exam_routine_content,
            "Question Paper": self.load_question_paper_content,
            "Subject Grading": self.load_subject_grading_content
        }
        
        # --- Function call to make navigation buttons ---
        self.create_nav_buttons(acad_menu, self.acad_frames, self.acad_loaders, default="Assignment")
        self.create_nav_buttons(exam_menu, self.exam_frames, self.exam_loaders, default="Exam Routine")
    # creates  menu frames 
    def create_menu_frame(self, parent):
        menu = ctk.CTkFrame(parent, fg_color="transparent",corner_radius=50)
        menu.pack(fill="both", pady=10, padx=10)
        return menu

    # create content frames
    def create_content_frame(self, parent):
        frame = ctk.CTkFrame(parent, corner_radius=50,fg_color="transparent", border_width=5, border_color="#d0d0d0",)
        return frame

    # deletes frames content
    def clear_frame(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()
    
    # shows only the semected frame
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
                                text_color="#333",anchor=CENTER,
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


    def load_question_paper_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📆 Question Paper", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="View Schedule").pack(pady=10)

    def load_subject_grading_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📊  Subject Markings", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="Download Result").pack(pady=10)

    def load_exam_routine_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="💬 Exam routine", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkTextbox(frame, width=500, height=100).pack(pady=10)
        ctk.CTkButton(frame, text="Send Feedback").pack(pady=5)


##########################Admin Menu Options##################
class Admin(Main_structure):
    def create_buttons(self):
        # Create admin-specific buttons inside the topframe or any other frame
        #using the common tab view used in main class
        #creating tabs for each sub menu
        admin_dept_tab=self.home_tab.add("Departments")
        admin_program_tab=self.home_tab.add("Programs")
        admin_stu_tab=self.home_tab.add("Students")

        # --- Tabs to show contents
        admin_dept_menu = self.create_menu_frame(admin_dept_tab)
        admin_program_menu = self.create_menu_frame(admin_program_tab)
        admin_stu_menu=self.create_menu_frame(admin_stu_tab)

        # --- Frames and Loaders ---
        self.admin_dept_frames = {
            "Departments": self.create_content_frame(admin_dept_tab),
            "Add Professor": self.create_content_frame(admin_dept_tab),
            "Examination": self.create_content_frame(admin_dept_tab),
            "Results": self.create_content_frame(admin_dept_tab),
            "Complain": self.create_content_frame(admin_dept_tab),
            "Leave Requests": self.create_content_frame(admin_dept_tab),
            "Calendar": self.create_content_frame(admin_dept_tab)
        }
        self.admin_dept_loaders = {
            "Departments": self.load_admin_depaetment_content,
            "Add Professsor": self.load_admin_add_professor__content,
            "Examination": self.load_admin_exam_control_content,
            "Results": self.load_admin_results_content,
            "Complain": self.load_admin_complain_content,
            "Leave": self.load_admin_leave_content,
            "Calendar": self.load_calendar_content
        }

        self.admin_program_frames = {
            "Available Programs": self.create_content_frame(admin_program_tab),
            "Add Program": self.create_content_frame(admin_program_tab),
            "Delete Program": self.create_content_frame(admin_program_tab)
        }
        self.admin_program_loaders = {
            "Available Programs": self.load_admin_available_program_content,
            "Add Program": self.load_admin_add_proram_content,
            "Delete Program": self.load_admin_delete_program_content
        }
        
        self.admin_student_frames={
            "Add Student":self.create_content_frame(admin_stu_tab),
            "Remove Student":self.create_content_frame(admin_stu_tab)
        }
        self.admin_student_loaders = {
            "Add Student": self.load_admin_add_student_content,
            "Remove Student": self.load_admin_remove_student_content
        }
        
        # --- Function call to make navigation buttons ---
        self.create_nav_buttons(admin_dept_menu, self.admin_dept_frames, self.admin_dept_loaders, default="Departments")
        self.create_nav_buttons(admin_program_menu, self.admin_program_frames, self.admin_program_loaders, default="Available Programs")
        self.create_nav_buttons(admin_stu_menu, self.admin_student_frames, self.admin_student_loaders, default="Add Student")
        
    # creates  menu frames when the function is called
    def create_menu_frame(self, parent):
        menu = ctk.CTkFrame(parent, fg_color="transparent",corner_radius=50)
        menu.pack(fill="both", pady=10, padx=10)
        return menu

    # create content frames
    def create_content_frame(self, parent):
        frame = ctk.CTkFrame(parent, corner_radius=50,fg_color="transparent", border_width=5, border_color="#d0d0d0",)
        return frame

    # deletes frames content
    def clear_frame(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()
    
    # shows only the semected frame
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
                                text_color="#333",anchor=CENTER,
                                command=lambda k=key: self.show_only(frames_dict, k, loader_dict[k]))
            btn.grid(row=0, column=idx, padx=5, pady=5)
        self.show_only(frames_dict, default, loader_dict[default])

    # --- Content Loaders ---
    # ---- Starting from Admin Departments 
    def load_admin_depaetment_content(self, frame):
        self.clear_frame(frame)
        depaerment_label=ctk.CTkLabel(frame,text="Depaerments",font=("Helvetica", 20, "bold")).grid(row=0,column=0)

    def load_admin_add_professor__content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="🗓️ Routine", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="Download Routine PDF").pack(pady=10)

    def load_admin_exam_control_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📚 Library", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkEntry(frame, placeholder_text="Search for books...").pack(pady=5)
        ctk.CTkButton(frame, text="Search").pack(pady=5)

    def load_admin_results_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📄 Lecture Notes", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="Download All Notes").pack(pady=10)

    def load_admin_complain_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📝 Complain Box", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkTextbox(frame, width=500, height=100).pack(pady=10)
        ctk.CTkButton(frame, text="Submit Complain").pack(pady=5)

    def load_admin_leave_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📆 Leave Application", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkEntry(frame, placeholder_text="Reason for leave").pack(pady=5)
        ctk.CTkButton(frame, text="Submit Request").pack(pady=10)

    def load_calendar_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📅 Academic Calendar", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="View Calendar PDF").pack(pady=10)


    # ---- Program buttons functions
    def load_admin_available_program_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📆 Question Paper", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="View Schedule").pack(pady=10)

    def load_admin_add_proram_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📊  Subject Markings", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="Download Result").pack(pady=10)
    
    def load_admin_delete_program_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="📊  Subject Markings", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkButton(frame, text="Download Result").pack(pady=10)
    
    #--- student button functions
    def load_admin_add_student_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="💬 Exam routine", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkTextbox(frame, width=500, height=100).pack(pady=10)
        ctk.CTkButton(frame, text="Send Feedback").pack(pady=5)
    
    def load_admin_remove_student_content(self, frame):
        self.clear_frame(frame)
        ctk.CTkLabel(frame, text="💬 Exam routine", font=("Helvetica", 20, "bold")).pack(pady=15)
        ctk.CTkTextbox(frame, width=500, height=100).pack(pady=10)
        ctk.CTkButton(frame, text="Send Feedback").pack(pady=5)



################ Main App Class
class App:
    def __init__(self, user_type):
        super().__init__()
        self.user_type = user_type
        self.window = ctk.CTk()
        self.window.title("HWIC Knockoff Carbon Copy")
        self.user = None

        # Create the buttons according to user type
        self.create_user_buttons()

    def create_user_buttons(self):
        if self.user_type == 'student':
            self.user = Student(self.window)
        elif self.user_type == 'professor':
            self.user = Professor(self.window)
        elif self.user_type == 'admin':
            self.user = Admin(self.window)

        # Create buttons for the selected user type
        self.user.create_buttons()

    def run(self):
        self.window.mainloop()

# Start the Application with Login
if __name__ == "__main__":
    root = ctk.CTk()
    login_window = LoginWindow(root)
    root.mainloop()
