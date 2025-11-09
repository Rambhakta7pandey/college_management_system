from tkinter import *
import customtkinter as custk
from PIL import Image, ImageTk
import db_connect

# Default theme
custk.set_appearance_mode("System")  # light, dark, system
custk.set_default_color_theme("blue")  # blue, lightblue, green
custk.set_window_scaling(False)

# Main class
class Student_Main_Menu(custk.CTk):
    # Initialize function
    def __init__(self):
        super().__init__()
        self.title("College App Knockoff")
        self.geometry("900x900")
        
        # Adding mainframe
        # top frame 
        self.topframe = custk.CTkFrame(self)
        self.topframe.grid(row=0, column=0, columnspan=2, sticky="ew", padx=10, pady=10)

        # creating frames for top buttons
        # menu frame
        self.menuframe = custk.CTkFrame(self)
        self.menuframe.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)
        # notice frame
        self.noticeframe = custk.CTkFrame(self)
        self.noticeframe.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)
        # chat frame
        self.chatframe = custk.CTkFrame(self)
        self.chatframe.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)
        # profile frame
        self.profileframe = custk.CTkFrame(self)
        self.profileframe.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)
        #settings frame
        self.settingsframe = custk.CTkFrame(self)
        self.settingsframe.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)

        # main menu frames
        # right frame
        self.rightframe = custk.CTkFrame(self.menuframe)
        self.rightframe.grid(row=1, column=0, sticky="nswe", padx=10, pady=10)
        # center Frames
        self.centerframe = custk.CTkFrame(self.menuframe)
        self.centerframe.grid(row=1, column=1, sticky="nswe", padx=10, pady=10)
        # three frames inside center frame for different section
        self.centertopframe = custk.CTkFrame(self.centerframe)
        self.centertopframe.grid(row=0, column=0, sticky="nswe", padx=10, pady=10)
        self.centermidframe = custk.CTkFrame(self.centerframe)
        self.centermidframe.grid(row=1, column=0, sticky="nswe", padx=10, pady=10)
        self.centerthirdframe = custk.CTkFrame(self.centerframe)
        self.centerthirdframe.grid(row=2, column=0, sticky="nswe", padx=10, pady=10)

        #profile menu frames
        self.pr1=custk.CTkFrame(self.profileframe)
        self.pr1.grid(pady=20,padx=450,row=450,column=0,rowspan=2,sticky="ns")
        self.pr2=custk.CTkFrame(self.profileframe)
        self.pr2.grid(pady=20,padx=20,row=0,column=1,sticky="nsew")
        self.pr2.grid_forget()

        # Dynamically resizing: make grid rows and columns resizable
        self.grid_rowconfigure(0, weight=0)  # Top frame doesn't need to grow
        self.grid_columnconfigure(0, weight=0)  # Left column doesn't grow
        self.grid_rowconfigure(1, weight=1)  # Right and center frames grow
        self.grid_columnconfigure(1, weight=1)

        # top frame buttons
        # home button
        self.homeicon = custk.CTkImage(Image.open('images/home.png'))
        self.home_button = custk.CTkButton(self.topframe, text="Home", corner_radius=50, fg_color="blue", command=lambda: self.show_frame(self.menuframe))
        self.home_button.configure(image=self.homeicon, compound=LEFT, font=("Helvetica", 30))
        self.home_button.grid(row=0, column=0, padx=30)  # Use grid for positioning
        # notice Menu
        self.noticeicon = custk.CTkImage(Image.open("images/notice.png"))
        self.notice_button = custk.CTkButton(self.topframe, text="Notice", corner_radius=50, fg_color="blue", command=lambda: self.show_frame(self.noticeframe))
        self.notice_button.configure(image=self.noticeicon, compound=LEFT, font=("Helvetica", 30))
        self.notice_button.grid(row=0, column=1, padx=30)  # Use grid for positioning
        # chat menu
        self.chaticon = custk.CTkImage(Image.open("images/chat.png"))
        self.chat_button = custk.CTkButton(self.topframe, text="Chat", corner_radius=50, fg_color="blue", command=lambda: self.show_frame(self.chatframe))
        self.chat_button.configure(image=self.chaticon, compound=LEFT, font=("Helvetica", 30))
        self.chat_button.grid(row=0, column=2, padx=30)  # Use grid for positioning
        # profile
        self.profileicon = custk.CTkImage(Image.open("images/profile.png"))
        self.profile_button = custk.CTkButton(self.topframe, text="Profile", corner_radius=50, fg_color="blue", command=lambda: self.show_frame(self.profileframe))
        self.profile_button.configure(image=self.profileicon, compound=LEFT, font=("Helvetica", 30))
        self.profile_button.grid(row=0, column=3, padx=30, sticky="ew") 
        # settings
        self.settingicon = custk.CTkImage(Image.open("images/settings.png"))
        self.setting_button = custk.CTkButton(self.topframe, text="Setting", corner_radius=50, fg_color="blue", command=lambda: self.show_frame(self.settingsframe))
        self.setting_button.configure(image=self.settingicon, compound=LEFT, font=("Helvetica", 30))
        self.setting_button.grid(row=0, column=4, padx=30, sticky="ew") 

        # right frame buttons
        self.academic_buton=custk.CTkButton(self.rightframe,text="Academic", font=("Helvetica",20), corner_radius=50)
        self.academic_buton.grid(row=0,column=0,padx=10,pady=20)
        self.exam_buton=custk.CTkButton(self.rightframe,text="Exam", font=("Helvetica",20), corner_radius=50)
        self.exam_buton.grid(row=1,column=0,padx=10,pady=40)
        self.billings_buton=custk.CTkButton(self.rightframe,text="Billings", font=("Helvetica",20), corner_radius=50)
        self.billings_buton.grid(row=2,column=0,padx=10,pady=40)
        
        # center top buttons for academic
        self.assignment_buton=custk.CTkButton(self.centertopframe,text="Assignment", font=("Helvetica",20), corner_radius=50)
        self.assignment_buton.grid(row=0,column=0,padx=10,pady=20)
        self.routine_buton=custk.CTkButton(self.centertopframe,text="Routine", font=("Helvetica",20), corner_radius=50)
        self.routine_buton.grid(row=0,column=1,padx=40,pady=20)
        self.library_buton=custk.CTkButton(self.centertopframe,text="Library", font=("Helvetica",20), corner_radius=50)
        self.library_buton.grid(row=0,column=2,padx=10,pady=20)
        self.notes_buton=custk.CTkButton(self.centertopframe,text="Notes", font=("Helvetica",20), corner_radius=50)
        self.notes_buton.grid(row=0,column=3,padx=10,pady=20)
        self.complain_buton=custk.CTkButton(self.centertopframe,text="Complain", font=("Helvetica",20), corner_radius=50)
        self.complain_buton.grid(row=0,column=4,padx=40,pady=20)
        self.leave_buton=custk.CTkButton(self.centertopframe,text="Leave", font=("Helvetica",20), corner_radius=50)
        self.leave_buton.grid(row=0,column=5,padx=10,pady=20)
        self.cal_buton=custk.CTkButton(self.centertopframe,text="Calender", font=("Helvetica",20), corner_radius=50)
        self.cal_buton.grid(row=1,column=0,padx=10,pady=20)

        # center mid buttons
        self.exam_routine_buton=custk.CTkButton(self.centermidframe,text="Exam Routine", font=("Helvetica",20), corner_radius=50)
        self.exam_routine_buton.grid(row=0,column=0,padx=10,pady=20)
        self.result_buton=custk.CTkButton(self.centermidframe,text="Result", font=("Helvetica",20), corner_radius=50)
        self.result_buton.grid(row=0,column=1,padx=40,pady=20)
        self.feedback_buton=custk.CTkButton(self.centermidframe,text="Feedback", font=("Helvetica",20), corner_radius=50)
        self.feedback_buton.grid(row=0,column=2,padx=10,pady=20)
        
        # billings
        self.bill_buton=custk.CTkButton(self.centerthirdframe,text="Not Available at the moment", font=("Helvetica",20), corner_radius=50)
        self.bill_buton.grid(row=0,column=2,padx=10,pady=20)
        
        #checking functionality
        #self.exam1_routine_buton=custk.CTkButton(self.noticeframe,text="Exam Routine", font=("Helvetica",20), corner_radius=50)
        #self.exam1_routine_buton.grid(row=0,column=0,padx=10,pady=20)
        #self.exam2_routine_buton=custk.CTkButton(self.chatframe,text="Exam2 Routine", font=("Helvetica",20), corner_radius=50)
        #self.exam2_routine_buton.grid(row=0,column=0,padx=10,pady=20)
        #self.exam3_routine_buton=custk.CTkButton(self.profileframe,text="Exam  profile Routine", font=("Helvetica",20), corner_radius=50)
        #self.exam3_routine_buton.grid(row=0,column=0,padx=10,pady=20)
        
        # notice frame buttons and features
        notice_image=custk.CTkImage(light_image=Image.open('images/nn.png'),
                    dark_image=Image.open('images/nn.png'),
                size=(600,700))
        notice_label=custk.CTkLabel(self.noticeframe,text="",image=notice_image)
        notice_label.pack(pady=10)
        # chat frame buttons
        chat_label=custk.CTkLabel(self.chatframe,text="",image=notice_image)
        chat_label.pack(pady=10)

        # Profile buttons
        #frame 1 Buttons
        self.view_profile=custk.CTkButton(self.pr1,text="View Profile",
                                         font=("Helvetica",20), corner_radius=50)
        self.view_profile.pack(padx=30,pady=20)
        #frame 2 buttons
        self.change_pass=custk.CTkButton(self.pr1,text="Change Password",
                                         font=("Helvetica",20), corner_radius=50)
        self.change_pass.pack(padx=30,pady=20)
        self.poli_cy=custk.CTkButton(self.pr1,text="Privacy Policy",
                                         font=("Helvetica",20), corner_radius=50)
        self.poli_cy.pack(padx=30,pady=20)
        self.log_out=custk.CTkButton(self.pr1,text="Log Out",
                                         font=("Helvetica",20), corner_radius=50)
        self.log_out.pack(padx=30,pady=20)

        # settings butons
        self.dark_theme=custk.CTkButton(self.settingsframe,text="Change Theme",
                                         font=("Helvetica",20), corner_radius=50,
                                         command=lambda: custk.set_appearance_mode("light"))
        self.dark_theme.pack(padx=30,pady=20)
        self.follow_us=custk.CTkButton(self.settingsframe,text="Follow US",
                                         font=("Helvetica",20), corner_radius=50)
        self.follow_us.pack(padx=30,pady=20)
        self.terms=custk.CTkButton(self.settingsframe,text="Terms and Conditions",
                                         font=("Helvetica",20), corner_radius=50)
        self.terms.pack(padx=30,pady=20)

        # Hide all frames initially
        self.hide_all_frames()
        # Show the default frame (Home)
        self.show_frame(self.menuframe)
    mode="dark"
    def light_dark():
        global mode
        if mode=="dark":
            custk.set_appearance_mode("light")
            mode="light"
        else:
            custk.set_appearance_mode("light")
            mode="dark" 

    def show_frame(self, frame):
        """Hide all frames and show the requested one."""
        self.hide_all_frames()
        frame.grid(row=1, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)  # Ensure the frame is shown

    def hide_all_frames(self):
        """Hide all frames by calling grid_forget."""
        self.menuframe.grid_forget()
        self.noticeframe.grid_forget()
        self.chatframe.grid_forget()
        self.profileframe.grid_forget()
        self.settingsframe.grid_forget()

# Defining app and creating an object for the app's mainloop
mainmenu = Student_Main_Menu()
mainmenu.mainloop()

