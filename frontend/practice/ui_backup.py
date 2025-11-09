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
                    anchor=CENTER)
        self.home_tab.pack(padx=5,pady=10)
        # notice frame
        self.noticeframe = ctk.CTkScrollableFrame(self.master,corner_radius=50)
        self.noticeframe.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)
        
        # chat frame
        self.chatframe = ctk.CTkScrollableFrame(self.master,corner_radius=50)
        self.chatframe.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)
        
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
                                          command=lambda: self.show_frame(self.menuframe))
        self.home_button.configure(image=self.homeicon, compound=LEFT, font=("Helvetica", 30))
        self.home_button.grid(row=0, column=0, padx=30)  # Use grid for positioning
        # notice Menu
        self.noticeicon = ctk.CTkImage(Image.open("images/notice.png"))
        self.notice_button = ctk.CTkButton(self.topframe, text="Notice", corner_radius=50,
                                            command=lambda: self.show_frame(self.noticeframe))
        self.notice_button.configure(image=self.noticeicon, compound=LEFT, font=("Helvetica", 30))
        self.notice_button.grid(row=0, column=1, padx=30)  # Use grid for positioning
        # chat menu
        self.chaticon = ctk.CTkImage(Image.open("images/chat.png"))
        self.chat_button = ctk.CTkButton(self.topframe, text="Chat", corner_radius=50,
                                          command=lambda: self.show_frame(self.chatframe))
        self.chat_button.configure(image=self.chaticon, compound=LEFT, font=("Helvetica", 30))
        self.chat_button.grid(row=0, column=2, padx=30)  # Use grid for positioning
        #analysis menu
        self.analysisicon = ctk.CTkImage(Image.open("images/chat.png"))
        self.analysis_button = ctk.CTkButton(self.topframe, text="Analysis", corner_radius=50,
                                          command=lambda: self.show_frame(self.analysisframe))
        self.analysis_button.configure(image=self.analysisicon, compound=LEFT, font=("Helvetica", 30))
        self.analysis_button.grid(row=0, column=3, padx=30)  # Use grid for positioning
        # profile
        self.profileicon = ctk.CTkImage(Image.open("images/profile.png"))
        self.profile_button = ctk.CTkButton(self.topframe, text="Profile", corner_radius=50,
                                             command=lambda: self.show_frame(self.profileframe))
        self.profile_button.configure(image=self.profileicon, compound=LEFT, font=("Helvetica", 30))
        self.profile_button.grid(row=0, column=4, padx=30, sticky="ew") 
        # settings
        self.settingicon = ctk.CTkImage(Image.open("images/settings.png"))
        self.setting_button = ctk.CTkButton(self.topframe, text="Setting", corner_radius=50,
                                             command=lambda: self.show_frame(self.settingsframe))
        self.setting_button.configure(image=self.settingicon, compound=LEFT, font=("Helvetica", 30))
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
        ###############################chat frame buttons default##########################################
        chat_label=ctk.CTkLabel(self.chatframe,text="",image=notice_image)
        chat_label.pack(pady=10)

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
        self.chatframe.grid_forget()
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
                     text="Lorem ipsum dolor sit amet, consectetur adipiscing elit...",
                     wraplength=300, font=("Arial", 12), text_color="white").place(relx=0.1, rely=0.4)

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

        signup_label = ctk.CTkLabel(self.right_panel, text="New User? Signup", text_color="blue", cursor="hand2")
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
        # Create student-specific buttons inside the topframe or any other frame
        # #creating tabs for each sub menu
        academic_tab=self.home_tab.add("Academic")
        exam_menu_tab=self.home_tab.add("Examination")
        account_menu_tab=self.home_tab.add("Account")
        ###creating frames for managing all the buttons and features
        stu_acad_tab=ctk.CTkFrame(academic_tab,corner_radius=50)
        stu_acad_tab.grid(padx=30,pady=10,row=0,column=0)

        stu_exam_tab=ctk.CTkFrame(exam_menu_tab,corner_radius=50)
        stu_exam_tab.grid(padx=30,pady=10,row=0,column=0)
        
        stu_exam_tab=ctk.CTkFrame(account_menu_tab,corner_radius=50)
        stu_exam_tab.grid(padx=30,pady=10,row=0,column=0)
        
        # center top buttons for academic
        self.assignment_buton=ctk.CTkButton(stu_acad_tab,text="Assignment", font=("Helvetica",18),
                                        corner_radius=50,command=self.acad_buttons_toggle_frame)
        self.assignment_buton.grid(row=0,column=0,padx=10,pady=20)
        self.routine_buton=ctk.CTkButton(stu_acad_tab,text="Routine", font=("Helvetica",18),
                                        corner_radius=50,command=self.stu_routine_function)
        self.routine_buton.grid(row=0,column=1,padx=10,pady=20)
        self.library_buton=ctk.CTkButton(stu_acad_tab,text="Library", font=("Helvetica",18),
                                        corner_radius=50,command=self.stu_library_function)
        self.library_buton.grid(row=0,column=2,padx=10,pady=20)
        self.notes_buton=ctk.CTkButton(stu_acad_tab,text="Lecture Notes", font=("Helvetica",18),
                                       corner_radius=50,command=self.stu_lecture_notes_function)
        self.notes_buton.grid(row=0,column=3,padx=10,pady=20)
        self.complain_buton=ctk.CTkButton(stu_acad_tab,text="Complain", font=("Helvetica",18),
                                        corner_radius=50,command=self.stu_complain_function)
        self.complain_buton.grid(row=0,column=4,padx=10,pady=20)
        self.leave_buton=ctk.CTkButton(stu_acad_tab,text="Leave", font=("Helvetica",18),
                                       corner_radius=50,command=self.stu_leave_function)
        self.leave_buton.grid(row=0,column=5,padx=10,pady=20)
        ########calender is imported from main class
        #####please check to confirm
        self.cal_buton=ctk.CTkButton(stu_acad_tab,text="Calender", font=("Helvetica",18),
                                     corner_radius=50,command=self.all_seeying_calender)
        self.cal_buton.grid(row=0,column=6,padx=10,pady=20)

        # center mid buttons
        self.exam_routine_buton=ctk.CTkButton(stu_exam_tab,text="Exam Routine", font=("Helvetica",18),
                                              corner_radius=50,command=self.stu_exam_routine_function)
        self.exam_routine_buton.grid(row=0,column=0,padx=10,pady=20)
        self.result_buton=ctk.CTkButton(stu_exam_tab,text="Result", font=("Helvetica",18),
                                        corner_radius=50,command=self.stu_result_function)
        self.result_buton.grid(row=0,column=1,padx=10,pady=20)
        self.feedback_buton=ctk.CTkButton(stu_exam_tab,text="Feedback", font=("Helvetica",18),
                                          corner_radius=50,command=self.stu_feedback_function)
        self.feedback_buton.grid(row=0,column=2,padx=10,pady=20)
        
        # billings
        self.bill_buton=ctk.CTkButton(stu_exam_tab,text="Not Available at the moment", font=("Helvetica",18),
                                      corner_radius=50)
        self.bill_buton.grid(row=0,column=0,padx=40,pady=20)
    def acad_buttons_toggle_frame(self):
        pass
    def exam_buttons_toggel_frame(self):
        pass
    def stu_routine_function(self):
        pass

    def stu_library_function(self):
        pass

    def stu_lecture_notes_function(self):
        pass
    
    def stu_complain_function(self):
        pass

    def stu_leave_function(self):
        pass

    def stu_exam_routine_function(self):
        pass

    def stu_result_function(self):
        pass

    def stu_feedback_function(self):
        pass


##################################Professor Menu Options################
class Professor(Main_structure):
    def create_buttons(self):
        # Create professor-specific buttons inside the topframe or any other frame
        #using the tab view created in mian class to generate the tabs
        # #creating tabs for each sub menu
        proff_academic_tab=self.home_tab.add("Academic")
        proff_exam_menu_tab=self.home_tab.add("Examination")
        proff_account_menu_tab=self.home_tab.add("Account")
        ###creating frames for managing all the buttons and features
        proff_acad_frame=ctk.CTkFrame(proff_academic_tab,corner_radius=50)
        proff_acad_frame.grid(padx=30,pady=10,row=0,column=0)
        proff_exam_frame=ctk.CTkFrame(proff_exam_menu_tab,corner_radius=50)
        proff_exam_frame.grid(padx=30,pady=10,row=0,column=0)
        
        proff_acc_frame=ctk.CTkFrame(proff_account_menu_tab,corner_radius=50)
        proff_acc_frame.grid(padx=30,pady=10,row=0,column=0)
        
        # center top buttons for academic
        self.assignment_buton=ctk.CTkButton(proff_acad_frame,text="Assignment", font=("Helvetica",18),
                                            corner_radius=50)
        self.assignment_buton.grid(row=0,column=0,padx=10,pady=20)
        self.routine_buton=ctk.CTkButton(proff_acad_frame,text="Routine", font=("Helvetica",18),
                                         corner_radius=50)
        self.routine_buton.grid(row=0,column=1,padx=10,pady=20)
        self.library_buton=ctk.CTkButton(proff_acad_frame,text="Library", font=("Helvetica",18),
                                         corner_radius=50)
        self.library_buton.grid(row=0,column=2,padx=10,pady=20)
        self.notes_buton=ctk.CTkButton(proff_acad_frame,text="Notes", font=("Helvetica",18),
                                       corner_radius=50)
        self.notes_buton.grid(row=0,column=3,padx=10,pady=20)
        self.complain_buton=ctk.CTkButton(proff_acad_frame,text="Complain", font=("Helvetica",18),
                                          corner_radius=50)
        self.complain_buton.grid(row=0,column=4,padx=10,pady=20)
        self.leave_buton=ctk.CTkButton(proff_acad_frame,text="Leave", font=("Helvetica",18),
                                       corner_radius=50)
        self.leave_buton.grid(row=0,column=5,padx=10,pady=20)
        self.cal_buton=ctk.CTkButton(proff_acad_frame,text="Calender", font=("Helvetica",18),
                                     corner_radius=50)
        self.cal_buton.grid(row=0,column=6,padx=10,pady=20)

        #professors exam centered buttons
        self.exam_routine_buton=ctk.CTkButton(proff_exam_frame,text="Exam Routine", font=("Helvetica",18),
                                              corner_radius=50)
        self.exam_routine_buton.grid(row=0,column=0,padx=10,pady=20)
        self.result_buton=ctk.CTkButton(proff_exam_frame,text="Question Paper", font=("Helvetica",18),
                                        corner_radius=50)
        self.result_buton.grid(row=0,column=1,padx=10,pady=20)
        self.feedback_buton=ctk.CTkButton(proff_exam_frame,text="Subject Results", font=("Helvetica",18),
                                          corner_radius=50)
        self.feedback_buton.grid(row=1,column=0,padx=10,pady=20)
        
        # billings
        self.bill_buton=ctk.CTkButton(proff_acc_frame,text="Not Available at the moment", font=("Helvetica",18),
                                      corner_radius=50)
        self.bill_buton.grid(row=0,column=0,padx=40,pady=20)

    def view_students(self):
        print("Viewing Students...")

    def create_assignments(self):
        print("Creating Assignments...")


##########################Admin Menu Options##################
class Admin(Main_structure):
    def create_buttons(self):
        # Create admin-specific buttons inside the topframe or any other frame
        #using the common tab view used in main class
        #creating tabs for each sub menu
        self.admin_dept_tab=self.home_tab.add("Departments")
        self.admin_program_tab=self.home_tab.add("Programs")
        self.admin_stu_tab=self.home_tab.add("Students")
        self.admin_account_menu_tab=self.home_tab.add("Account")
        self.admin_library_menu_tab=self.home_tab.add("Library")
        
        #creating mini frames for each tabs
        self.admin_stu_frame=ctk.CTkFrame(self.admin_stu_tab,corner_radius=50)
        self.admin_stu_frame.grid(padx=30,pady=10,row=0,column=0)
        self.program_frame=ctk.CTkFrame(self.admin_program_tab,corner_radius=50)
        self.program_frame.grid(padx=30,pady=10,row=0,column=0)
        self.department_frame=ctk.CTkFrame(self.admin_dept_tab,corner_radius=50)
        self.department_frame.grid(padx=30,pady=10,row=0,column=0)
        self.account_frame=ctk.CTkFrame(self.admin_account_menu_tab,corner_radius=50)
        self.account_frame.grid(padx=30,pady=10,row=0,column=0)
        self.library_frame=ctk.CTkFrame(self.admin_library_menu_tab,corner_radius=50)
        self.library_frame.grid(padx=30,pady=10,row=0,column=0)
        #####################admin buttons###################
        ##################Department Sections########
        self.add_dept=ctk.CTkButton(self.department_frame,text="Departments", font=("Helvetica",18),
                                    corner_radius=50)
        self.add_dept.grid(row=0,column=0,padx=10,pady=20)
        self.remove_proff=ctk.CTkButton(self.department_frame,text="Add Professor", font=("Helvetica",18),
                                        corner_radius=50)
        self.remove_proff.grid(row=0,column=1,padx=10,pady=20)
        self.examination_button=ctk.CTkButton(self.department_frame,text="Examination", font=("Helvetica",18),
                                              corner_radius=50)
        self.examination_button.grid(row=0,column=2,padx=10,pady=20)
        self.results_buton=ctk.CTkButton(self.department_frame,text="Results", font=("Helvetica",18),
                                         corner_radius=50)
        self.results_buton.grid(row=0,column=3,padx=10,pady=20)
        self.complain_buton=ctk.CTkButton(self.department_frame,text="Complain", font=("Helvetica",18),
                                          corner_radius=50)
        self.complain_buton.grid(row=0,column=4,padx=10,pady=20)
        self.leave_buton=ctk.CTkButton(self.department_frame,text="Leave", font=("Helvetica",18),
                                       corner_radius=50)
        self.leave_buton.grid(row=0,column=5,padx=10,pady=20)
        self.cal_buton=ctk.CTkButton(self.department_frame,text="Calender", font=("Helvetica",18),
                                     corner_radius=50)
        self.cal_buton.grid(row=0,column=9,padx=10,pady=20)

        ###################Progrm Section##################
        self.add_dept=ctk.CTkButton(self.program_frame,text="Add Department", font=("Helvetica",18),
                                    corner_radius=50)
        self.add_dept.grid(row=0,column=0,padx=10,pady=20)
        self.remove_proff=ctk.CTkButton(self.program_frame,text="Add Professor", font=("Helvetica",18),
                                        corner_radius=50)
        self.remove_proff.grid(row=0,column=1,padx=10,pady=20)
        self.examination_button=ctk.CTkButton(self.program_frame,text="Examination", font=("Helvetica",18),
                                              corner_radius=50)
        self.examination_button.grid(row=0,column=2,padx=10,pady=20)
        self.results_buton=ctk.CTkButton(self.program_frame,text="Results", font=("Helvetica",18),
                                         corner_radius=50)
        self.results_buton.grid(row=0,column=3,padx=10,pady=20)
        self.complain_buton=ctk.CTkButton(self.program_frame,text="Complain", font=("Helvetica",18),
                                          corner_radius=50)
        self.complain_buton.grid(row=0,column=4,padx=10,pady=20)
        self.leave_buton=ctk.CTkButton(self.program_frame,text="Leave", font=("Helvetica",18),
                                       corner_radius=50)
        self.leave_buton.grid(row=0,column=5,padx=10,pady=20)
        self.cal_buton=ctk.CTkButton(self.program_frame,text="Calender", font=("Helvetica",18),
                                     corner_radius=50)
        self.cal_buton.grid(row=0,column=9,padx=10,pady=20)
     
        #####Students Section###########
        self.add_student=ctk.CTkButton(self.admin_stu_frame,text="Add Student", font=("Helvetica",18),
                                       corner_radius=50,command=self.add_students)
        self.add_student.grid(row=0,column=0,padx=10,pady=20)
        self.remove_student=ctk.CTkButton(self.admin_stu_frame,text="Remove Student", font=("Helvetica",18),
                                          corner_radius=50)
        self.remove_student.grid(row=0,column=1,padx=10,pady=20)
        self.examination_button=ctk.CTkButton(self.admin_stu_frame,text="Examination", font=("Helvetica",18),
                                              corner_radius=50)
        self.examination_button.grid(row=0,column=2,padx=10,pady=20)
        self.results_buton=ctk.CTkButton(self.admin_stu_frame,text="Results", font=("Helvetica",18),
                                         corner_radius=50)
        self.results_buton.grid(row=0,column=3,padx=10,pady=20)
        self.complain_buton=ctk.CTkButton(self.admin_stu_frame,text="Complain", font=("Helvetica",18),
                                          corner_radius=50)
        self.complain_buton.grid(row=0,column=4,padx=10,pady=20)
        self.leave_buton=ctk.CTkButton(self.admin_stu_frame,text="Leave", font=("Helvetica",18),
                                       corner_radius=50)
        self.leave_buton.grid(row=0,column=5,padx=10,pady=20)
        self.cal_buton=ctk.CTkButton(self.admin_stu_frame,text="Calender", font=("Helvetica",18),
                                     corner_radius=50)
        self.cal_buton.grid(row=0,column=9,padx=10,pady=20)

     
        ###################Account section ##################
        self.add_dept=ctk.CTkButton(self.account_frame,text="View Account", font=("Helvetica",18),
                                    corner_radius=50)
        self.add_dept.grid(row=0,column=0,padx=10,pady=20)
        self.remove_proff=ctk.CTkButton(self.account_frame,text="Give Salaryes", font=("Helvetica",18),
                                        corner_radius=50)
        self.remove_proff.grid(row=0,column=1,padx=10,pady=20)
        self.examination_button=ctk.CTkButton(self.account_frame,text="Annual Analysis", font=("Helvetica",18),
                                              corner_radius=50)
        self.examination_button.grid(row=0,column=2,padx=10,pady=20)

        ###################Library Section################
        self.add_dept=ctk.CTkButton(self.library_frame,text="Create Library", font=("Helvetica",18),
                                    corner_radius=50)
        self.add_dept.grid(row=0,column=0,padx=10,pady=20)
        self.remove_proff=ctk.CTkButton(self.library_frame,text="Add Books", font=("Helvetica",18),
                                        corner_radius=50)
        self.remove_proff.grid(row=0,column=1,padx=10,pady=20)
        self.examination_button=ctk.CTkButton(self.library_frame,text="Remove Books", font=("Helvetica",18),
                                              corner_radius=50)
        self.examination_button.grid(row=0,column=2,padx=10,pady=20)
        self.examination1_button=ctk.CTkButton(self.library_frame,text="Manage Authors", font=("Helvetica",18),
                                               corner_radius=50)
        self.examination1_button.grid(row=0,column=3,padx=10,pady=20)
        self.examination3_button=ctk.CTkButton(self.library_frame,text="Manage Publications", font=("Helvetica",18),
                                               corner_radius=50)
        self.examination3_button.grid(row=0,column=4,padx=10,pady=20)
        self.examination2_button=ctk.CTkButton(self.library_frame,text="Books Records & Logs", font=("Helvetica",18),
                                               corner_radius=50)
        self.examination2_button.grid(row=0,column=5,padx=10,pady=20)


    #############admin button functions##################
        #######Frame creation
    def add_students(self):
            self.admin_stu_add_frame=ctk.CTkScrollableFrame(self.admin_stu_tab,corner_radius=10)
            self.admin_stu_add_frame.grid(padx=30,pady=30,row=1,column=0,sticky="nsew")
                #######buttons and label creation###########
            registration_label=ctk.CTkLabel(self.admin_stu_add_frame,text="Registration No:").grid(row=0,column=0,padx=10)
            name_label=ctk.CTkLabel(self.admin_stu_add_frame,text="Full Name").grid(row=0,column=2,padx=10)
            dob_label=ctk.CTkLabel(self.admin_stu_add_frame,text="DOB").grid(row=1,column=0,padx=10)
            gender_label=ctk.CTkLabel(self.admin_stu_add_frame,text="Gender").grid(row=1,column=2,padx=10)
            address_label=ctk.CTkLabel(self.admin_stu_add_frame,text="Address").grid(row=2,column=0,padx=10)
            email_label=ctk.CTkLabel(self.admin_stu_add_frame,text="Email").grid(row=2,column=2,padx=10)
            phone_no_label=ctk.CTkLabel(self.admin_stu_add_frame,text="Phone NO:").grid(row=3,column=0,padx=10)
            enrollment_date_label=ctk.CTkLabel(self.admin_stu_add_frame,text="Enrollment Date").grid(row=3,column=2,padx=10)
            program_label=ctk.CTkLabel(self.admin_stu_add_frame,text="Program").grid(row=4,column=0,padx=10)
            gpa_label=ctk.CTkLabel(self.admin_stu_add_frame,text="GPA aquired").grid(row=4,column=2,padx=10)
            year_of_study_label=ctk.CTkLabel(self.admin_stu_add_frame,text="Year Of Study").grid(row=5,column=0,padx=10)
            status_label=ctk.CTkLabel(self.admin_stu_add_frame,text="Status").grid(row=5,column=2,padx=10)
            stu_password_label=ctk.CTkLabel(self.admin_stu_add_frame,text="Password").grid(row=6,column=0,padx=10)
                # creating entry boxex
            registration_box=Entry(self.admin_stu_add_frame)
            registration_box.grid(row=0,column=1,padx=10,pady=10)
            name_box=Entry(self.admin_stu_add_frame)
            name_box.grid(row=0,column=3,padx=10,pady=10)
            dob_box=Entry(self.admin_stu_add_frame)
            dob_box.grid(row=1,column=1,padx=10,pady=10)
            gender_box=Entry(self.admin_stu_add_frame)
            gender_box.grid(row=1,column=3,padx=10,pady=10)
            address_box=Entry(self.admin_stu_add_frame)
            address_box.grid(row=2,column=1,padx=10,pady=10)
            email_box=Entry(self.admin_stu_add_frame)
            email_box.grid(row=2,column=3,padx=10,pady=10)
            phone_box=Entry(self.admin_stu_add_frame)
            phone_box.grid(row=3,column=1,padx=10,pady=10)
            enrollment_box=Entry(self.admin_stu_add_frame)
            enrollment_box.grid(row=3,column=3,padx=10,pady=10)
            program_box=Entry(self.admin_stu_add_frame)
            program_box.grid(row=4,column=1,padx=10,pady=10)
            gpa_box=Entry(self.admin_stu_add_frame)
            gpa_box.grid(row=4,column=3,padx=10,pady=10)
            year_of_study_box=Entry(self.admin_stu_add_frame)
            year_of_study_box.grid(row=5,column=1,padx=10,pady=10)
            status_box=Entry(self.admin_stu_add_frame)
            status_box.grid(row=5,column=3,padx=10,pady=10)
            stu_password_box=Entry(self.admin_stu_add_frame)
            stu_password_box.grid(row=6,column=1,padx=10,pady=10)
            ###################passing as list###############
                #creating buttons
            add_customer_button=Button(self.admin_stu_add_frame,text="Add Student to Database",command=lambda:db_connect.add_student(registration_box.get(),name_box.get(),dob_box.get(),gender_box.get(),address_box.get(),email_box.get(),phone_box.get(),
                   enrollment_box.get(),program_box.get(),gpa_box.get(),year_of_study_box.get(),status_box.get(),stu_password_box.get()))
            add_customer_button.grid(row=15,column=0,padx=10,pady=10)
            clear_fields_button=Button(self.admin_stu_add_frame,text="Cancel",command=lambda:self.admin_stu_add_frame.destroy())
            clear_fields_button.grid(row=15,column=1,pady=10,padx=10)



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
