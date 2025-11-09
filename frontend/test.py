import customtkinter as ctk
from tkinter import messagebox
import threading
import time

# Mock API calls (replace with real API integration)
def api_get(endpoint, params=None):
    # Simulate network delay
    time.sleep(0.3)
    if endpoint == "books":
        return [
            {"id": 1, "title": "Python Programming", "category": "Programming", "author": "John Doe", "status": "available"},
            {"id": 2, "title": "Data Science 101", "category": "Data Science", "author": "Jane Smith", "status": "issued"},
        ]
    elif endpoint == "inventory":
        return {"available": 120, "issued": 45, "reserved": 10}
    elif endpoint == "users/history":
        return [
            {"book_title": "Python Programming", "borrowed_on": "2025-04-01", "returned_on": "2025-04-10"},
            {"book_title": "Data Science 101", "borrowed_on": "2025-05-01", "returned_on": None},
        ]
    elif endpoint == "overdue":
        return [
            {"book_title": "Data Science 101", "borrower": "Alice", "due_date": "2025-05-10", "days_overdue": 5, "penalty": "$5"},
        ]
    elif endpoint == "notifications":
        return [
            {"message": "Book 'Data Science 101' is due tomorrow for user Alice."},
            {"message": "Overdue book 'Data Science 101' for user Alice."},
        ]
    elif endpoint == "roles":
        return {"admin": ["full_access"], "staff": ["issue_return", "view_inventory"]}
    return []

def api_post(endpoint, data):
    time.sleep(0.3)
    return {"success": True, "message": "Operation completed successfully."}

# Main Application
class LibraryAdminApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window config
        self.title("College Library Management - Admin Panel")
        self.geometry("1100x700")
        self.minsize(900, 600)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # State variables
        self.current_user_role = None
        self.current_user = None
        self.theme_mode = ctk.StringVar(value="dark")

        # Layout: Sidebar + Main content
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self.sidebar = Sidebar(self, self.change_page, self.toggle_theme)
        self.sidebar.grid(row=0, column=0, sticky="ns")

        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.grid(row=0, column=1, sticky="nsew")
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        # Pages dictionary
        self.pages = {}
        self.create_pages()

        # Start at login page
        self.show_page("Login")

    def create_pages(self):
        self.pages["Login"] = LoginPage(self.container, self.login_success)
        self.pages["Dashboard"] = DashboardPage(self.container)
        self.pages["BookManagement"] = BookManagementPage(self.container)
        self.pages["IssueReturn"] = IssueReturnPage(self.container)
        self.pages["OverdueLost"] = OverdueLostPage(self.container)
        self.pages["UserHistory"] = UserHistoryPage(self.container)
        self.pages["Inventory"] = InventoryPage(self.container)
        self.pages["Notifications"] = NotificationsPage(self.container)

        for page in self.pages.values():
            page.grid(row=0, column=0, sticky="nsew")

    def show_page(self, page_name):
        if page_name != "Login" and not self.current_user:
            messagebox.showwarning("Unauthorized", "Please login first.")
            self.show_page("Login")
            return
        page = self.pages.get(page_name)
        if page:
            page.tkraise()
            if hasattr(page, "refresh"):
                page.refresh()

    def change_page(self, page_name):
        # Role-based access control example (can be extended)
        if page_name != "Login" and not self.current_user:
            messagebox.showwarning("Unauthorized", "Please login first.")
            self.show_page("Login")
            return

        # Example permission check: only admin can access BookManagement
        if page_name == "BookManagement" and self.current_user_role != "admin":
            messagebox.showerror("Access Denied", "You do not have permission to access Book Management.")
            return

        self.show_page(page_name)

    def login_success(self, username, role):
        self.current_user = username
        self.current_user_role = role
        self.sidebar.set_user(username, role)
        self.show_page("Dashboard")

    def toggle_theme(self):
        new_mode = "light" if self.theme_mode.get() == "dark" else "dark"
        ctk.set_appearance_mode(new_mode)
        self.theme_mode.set(new_mode)

# Sidebar with navigation and theme toggle
class Sidebar(ctk.CTkFrame):
    def __init__(self, parent, change_page_callback, toggle_theme_callback):
        super().__init__(parent, width=220, fg_color="#2B2B2B")
        self.change_page_callback = change_page_callback
        self.toggle_theme_callback = toggle_theme_callback
        self.grid_rowconfigure(10, weight=1)

        self.user_label = ctk.CTkLabel(self, text="Not logged in", font=ctk.CTkFont(size=14, weight="bold"))
        self.user_label.grid(row=0, column=0, padx=20, pady=15)

        self.btn_dashboard = ctk.CTkButton(self, text="Dashboard", command=lambda: self.change_page_callback("Dashboard"))
        self.btn_dashboard.grid(row=1, column=0, sticky="ew", padx=20, pady=5)

        self.btn_book_mgmt = ctk.CTkButton(self, text="Book Management", command=lambda: self.change_page_callback("BookManagement"))
        self.btn_book_mgmt.grid(row=2, column=0, sticky="ew", padx=20, pady=5)

        self.btn_issue_return = ctk.CTkButton(self, text="Issue/Return Books", command=lambda: self.change_page_callback("IssueReturn"))
        self.btn_issue_return.grid(row=3, column=0, sticky="ew", padx=20, pady=5)

        self.btn_overdue = ctk.CTkButton(self, text="Overdue & Lost Books", command=lambda: self.change_page_callback("OverdueLost"))
        self.btn_overdue.grid(row=4, column=0, sticky="ew", padx=20, pady=5)

        self.btn_user_history = ctk.CTkButton(self, text="User Book History", command=lambda: self.change_page_callback("UserHistory"))
        self.btn_user_history.grid(row=5, column=0, sticky="ew", padx=20, pady=5)

        self.btn_inventory = ctk.CTkButton(self, text="Inventory Overview", command=lambda: self.change_page_callback("Inventory"))
        self.btn_inventory.grid(row=6, column=0, sticky="ew", padx=20, pady=5)

        self.btn_notifications = ctk.CTkButton(self, text="Notifications", command=lambda: self.change_page_callback("Notifications"))
        self.btn_notifications.grid(row=7, column=0, sticky="ew", padx=20, pady=5)

        self.btn_logout = ctk.CTkButton(self, text="Logout", fg_color="#D9534F", hover_color="#C9302C", command=self.logout)
        self.btn_logout.grid(row=9, column=0, sticky="ew", padx=20, pady=15)

        self.toggle_theme_btn = ctk.CTkButton(self, text="Toggle Light/Dark Mode", command=self.toggle_theme_callback)
        self.toggle_theme_btn.grid(row=10, column=0, sticky="ew", padx=20, pady=10)

    def set_user(self, username, role):
        self.user_label.configure(text=f"{username} ({role.capitalize()})")

    def logout(self):
        self.set_user("Not logged in", "")
        self.change_page_callback("Login")

# Login Page
class LoginPage(ctk.CTkFrame):
    def __init__(self, parent, login_success_callback):
        super().__init__(parent)
        self.login_success_callback = login_success_callback

        self.grid_rowconfigure((0,1,2,3,4), weight=1)
        self.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(self, text="Library Admin Login", font=ctk.CTkFont(size=28, weight="bold"))
        title.grid(row=0, column=0, pady=(40, 10))

        self.username_entry = ctk.CTkEntry(self, placeholder_text="Username")
        self.username_entry.grid(row=1, column=0, padx=150, sticky="ew")

        self.password_entry = ctk.CTkEntry(self, placeholder_text="Password", show="*")
        self.password_entry.grid(row=2, column=0, padx=150, sticky="ew", pady=10)

        self.login_btn = ctk.CTkButton(self, text="Login", command=self.attempt_login)
        self.login_btn.grid(row=3, column=0, padx=150, sticky="ew")

        self.status_label = ctk.CTkLabel(self, text="", text_color="red")
        self.status_label.grid(row=4, column=0)

    def attempt_login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        # Simulate authentication (replace with real API call)
        if username == "user" and password == "123":
            self.status_label.configure(text="")
            self.login_success_callback(username, "admin")
        elif username == "staff" and password == "staff":
            self.status_label.configure(text="")
            self.login_success_callback(username, "staff")
        else:
            self.status_label.configure(text="Invalid username or password")

# Dashboard Page
class DashboardPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure((0,1,2), weight=1, uniform="a")

        self.stats_frames = {}
        self.create_widgets()

    def create_widgets(self):
        self.stats_frames["available"] = self.create_stat_card("Available Books", "0", 0)
        self.stats_frames["issued"] = self.create_stat_card("Issued Books", "0", 1)
        self.stats_frames["reserved"] = self.create_stat_card("Reserved Books", "0", 2)

    def create_stat_card(self, title, value, column):
        frame = ctk.CTkFrame(self, corner_radius=10)
        frame.grid(row=0, column=column, padx=20, pady=40, sticky="nsew")

        label_title = ctk.CTkLabel(frame, text=title, font=ctk.CTkFont(size=18, weight="bold"))
        label_title.pack(pady=(20, 10))

        label_value = ctk.CTkLabel(frame, text=value, font=ctk.CTkFont(size=36, weight="bold"), text_color="#4CAF50")
        label_value.pack(pady=(0, 20))

        return label_value

    def refresh(self):
        def fetch_inventory():
            inventory = api_get("inventory")
            self.stats_frames["available"].configure(text=str(inventory.get("available", 0)))
            self.stats_frames["issued"].configure(text=str(inventory.get("issued", 0)))
            self.stats_frames["reserved"].configure(text=str(inventory.get("reserved", 0)))

        threading.Thread(target=fetch_inventory, daemon=True).start()

# Book Management Page
class BookManagementPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        self.selected_book_id = None

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)

        # Left: Book list
        self.book_list_frame = ctk.CTkFrame(self)
        self.book_list_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        self.book_list_frame.grid_rowconfigure(1, weight=1)
        self.book_list_frame.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(self.book_list_frame, text="Books", font=ctk.CTkFont(size=20, weight="bold"))
        title.grid(row=0, column=0, sticky="w", pady=(0, 10), padx=10)

        self.book_listbox = ctk.CTkScrollableFrame(self.book_list_frame)
        self.book_listbox.grid(row=1, column=0, sticky="nsew", padx=10, pady=5)

        # Right: Book form
        self.book_form_frame = ctk.CTkFrame(self, width=320)
        self.book_form_frame.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        self.book_form_frame.grid_rowconfigure(8, weight=1)

        form_title = ctk.CTkLabel(self.book_form_frame, text="Add / Update Book", font=ctk.CTkFont(size=20, weight="bold"))
        form_title.grid(row=0, column=0, columnspan=2, pady=(0, 15))

        # Form fields
        self.entry_title = ctk.CTkEntry(self.book_form_frame, placeholder_text="Title")
        self.entry_title.grid(row=1, column=0, columnspan=2, sticky="ew", padx=10, pady=5)

        self.entry_author = ctk.CTkEntry(self.book_form_frame, placeholder_text="Author")
        self.entry_author.grid(row=2, column=0, columnspan=2, sticky="ew", padx=10, pady=5)

        self.entry_category = ctk.CTkEntry(self.book_form_frame, placeholder_text="Category")
        self.entry_category.grid(row=3, column=0, columnspan=2, sticky="ew", padx=10, pady=5)

        self.status_var = ctk.StringVar(value="available")
        self.status_menu = ctk.CTkOptionMenu(self.book_form_frame, values=["available", "issued", "reserved"], variable=self.status_var)
        self.status_menu.grid(row=4, column=0, columnspan=2, sticky="ew", padx=10, pady=5)

        self.btn_add_update = ctk.CTkButton(self.book_form_frame, text="Add Book", command=self.add_or_update_book)
        self.btn_add_update.grid(row=5, column=0, columnspan=2, sticky="ew", padx=10, pady=10)

        self.btn_delete = ctk.CTkButton(self.book_form_frame, text="Delete Book", fg_color="#D9534F", hover_color="#C9302C", command=self.delete_book)
        self.btn_delete.grid(row=6, column=0, columnspan=2, sticky="ew", padx=10, pady=5)

        self.status_label = ctk.CTkLabel(self.book_form_frame, text="", text_color="red")
        self.status_label.grid(row=7, column=0, columnspan=2, pady=5)

        self.books_data = []
        self.refresh()

    def refresh(self):
        def fetch_books():
            self.books_data = api_get("books")
            self.book_listbox.destroy()
            self.book_listbox = ctk.CTkScrollableFrame(self.book_list_frame)
            self.book_listbox.grid(row=1, column=0, sticky="nsew", padx=10, pady=5)
            for book in self.books_data:
                btn = ctk.CTkButton(self.book_listbox, text=f"{book['title']} ({book['category']})",
                                    command=lambda b=book: self.load_book(b), anchor="w")
                btn.pack(fill="x", pady=2, padx=5)

        threading.Thread(target=fetch_books, daemon=True).start()

    def load_book(self, book):
        self.selected_book_id = book["id"]
        self.entry_title.delete(0, "end")
        self.entry_title.insert(0, book["title"])
        self.entry_author.delete(0, "end")
        self.entry_author.insert(0, book["author"])
        self.entry_category.delete(0, "end")
        self.entry_category.insert(0, book["category"])
        self.status_var.set(book["status"])
        self.btn_add_update.configure(text="Update Book")
        self.status_label.configure(text="")

    def add_or_update_book(self):
        title = self.entry_title.get().strip()
        author = self.entry_author.get().strip()
        category = self.entry_category.get().strip()
        status = self.status_var.get()

        if not title or not author or not category:
            self.status_label.configure(text="All fields are required.")
            return

        data = {"title": title, "author": author, "category": category, "status": status}

        def api_call():
            if self.selected_book_id:
                # Update book
                response = api_post(f"books/{self.selected_book_id}/update", data)
            else:
                # Add book
                response = api_post("books/add", data)

            if response.get("success"):
                self.status_label.configure(text="Success!", text_color="green")
                self.selected_book_id = None
                self.btn_add_update.configure(text="Add Book")
                self.clear_form()
                self.refresh()
            else:
                self.status_label.configure(text="Failed to save book.", text_color="red")

        threading.Thread(target=api_call, daemon=True).start()

    def delete_book(self):
        if not self.selected_book_id:
            self.status_label.configure(text="Select a book to delete.")
            return

        if not messagebox.askyesno("Delete Confirmation", "Are you sure you want to delete this book?"):
            return

        def api_call():
            response = api_post(f"books/{self.selected_book_id}/delete", {})
            if response.get("success"):
                self.status_label.configure(text="Book deleted.", text_color="green")
                self.selected_book_id = None
                self.btn_add_update.configure(text="Add Book")
                self.clear_form()
                self.refresh()
            else:
                self.status_label.configure(text="Failed to delete book.", text_color="red")

        threading.Thread(target=api_call, daemon=True).start()

    def clear_form(self):
        self.entry_title.delete(0, "end")
        self.entry_author.delete(0, "end")
        self.entry_category.delete(0, "end")
        self.status_var.set("available")
        self.status_label.configure(text="")

# Issue/Return Books Page
class IssueReturnPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure((0,1), weight=1)

        # Issue Book Frame
        issue_frame = ctk.CTkFrame(self)
        issue_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        issue_frame.grid_columnconfigure(1, weight=1)

        title_issue = ctk.CTkLabel(issue_frame, text="Issue Book", font=ctk.CTkFont(size=20, weight="bold"))
        title_issue.grid(row=0, column=0, columnspan=2, pady=(0, 15))

        ctk.CTkLabel(issue_frame, text="Book ID:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.entry_issue_book_id = ctk.CTkEntry(issue_frame)
        self.entry_issue_book_id.grid(row=1, column=1, sticky="ew", padx=5, pady=5)

        ctk.CTkLabel(issue_frame, text="User ID:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.entry_issue_user_id = ctk.CTkEntry(issue_frame)
        self.entry_issue_user_id.grid(row=2, column=1, sticky="ew", padx=5, pady=5)

        self.btn_issue = ctk.CTkButton(issue_frame, text="Issue Book", command=self.issue_book)
        self.btn_issue.grid(row=3, column=0, columnspan=2, pady=10)

        self.issue_status = ctk.CTkLabel(issue_frame, text="", text_color="red")
        self.issue_status.grid(row=4, column=0, columnspan=2)

        # Return Book Frame
        return_frame = ctk.CTkFrame(self)
        return_frame.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        return_frame.grid_columnconfigure(1, weight=1)

        title_return = ctk.CTkLabel(return_frame, text="Return Book", font=ctk.CTkFont(size=20, weight="bold"))
        title_return.grid(row=0, column=0, columnspan=2, pady=(0, 15))

        ctk.CTkLabel(return_frame, text="Book ID:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
        self.entry_return_book_id = ctk.CTkEntry(return_frame)
        self.entry_return_book_id.grid(row=1, column=1, sticky="ew", padx=5, pady=5)

        ctk.CTkLabel(return_frame, text="User ID:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
        self.entry_return_user_id = ctk.CTkEntry(return_frame)
        self.entry_return_user_id.grid(row=2, column=1, sticky="ew", padx=5, pady=5)

        self.btn_return = ctk.CTkButton(return_frame, text="Return Book", command=self.return_book)
        self.btn_return.grid(row=3, column=0, columnspan=2, pady=10)

        self.return_status = ctk.CTkLabel(return_frame, text="", text_color="red")
        self.return_status.grid(row=4, column=0, columnspan=2)

    def issue_book(self):
        book_id = self.entry_issue_book_id.get().strip()
        user_id = self.entry_issue_user_id.get().strip()
        if not book_id or not user_id:
            self.issue_status.configure(text="Book ID and User ID are required.")
            return

        def api_call():
            response = api_post("issue", {"book_id": book_id, "user_id": user_id})
            if response.get("success"):
                self.issue_status.configure(text="Book issued successfully.", text_color="green")
                self.entry_issue_book_id.delete(0, "end")
                self.entry_issue_user_id.delete(0, "end")
            else:
                self.issue_status.configure(text="Failed to issue book.", text_color="red")

        threading.Thread(target=api_call, daemon=True).start()

    def return_book(self):
        book_id = self.entry_return_book_id.get().strip()
        user_id = self.entry_return_user_id.get().strip()
        if not book_id or not user_id:
            self.return_status.configure(text="Book ID and User ID are required.")
            return

        def api_call():
            response = api_post("return", {"book_id": book_id, "user_id": user_id})
            if response.get("success"):
                self.return_status.configure(text="Book returned successfully.", text_color="green")
                self.entry_return_book_id.delete(0, "end")
                self.entry_return_user_id.delete(0, "end")
            else:
                self.return_status.configure(text="Failed to return book.", text_color="red")

        threading.Thread(target=api_call, daemon=True).start()

# Overdue & Lost Books Page
class OverdueLostPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(self, text="Overdue & Lost Books", font=ctk.CTkFont(size=20, weight="bold"))
        title.grid(row=0, column=0, sticky="w", padx=20, pady=10)

        self.table_frame = ctk.CTkScrollableFrame(self)
        self.table_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)

        self.rows = []

    def refresh(self):
        def fetch_overdue():
            overdue_books = api_get("overdue")
            # Clear old rows
            for widget in self.table_frame.winfo_children():
                widget.destroy()

            headers = ["Book Title", "Borrower", "Due Date", "Days Overdue", "Penalty", "Action"]
            for col, header in enumerate(headers):
                lbl = ctk.CTkLabel(self.table_frame, text=header, font=ctk.CTkFont(weight="bold"))
                lbl.grid(row=0, column=col, padx=5, pady=5)

            for row_idx, book in enumerate(overdue_books, start=1):
                ctk.CTkLabel(self.table_frame, text=book["book_title"]).grid(row=row_idx, column=0, padx=5, pady=5)
                ctk.CTkLabel(self.table_frame, text=book["borrower"]).grid(row=row_idx, column=1, padx=5, pady=5)
                ctk.CTkLabel(self.table_frame, text=book["due_date"]).grid(row=row_idx, column=2, padx=5, pady=5)
                ctk.CTkLabel(self.table_frame, text=str(book["days_overdue"])).grid(row=row_idx, column=3, padx=5, pady=5)
                ctk.CTkLabel(self.table_frame, text=book["penalty"]).grid(row=row_idx, column=4, padx=5, pady=5)

                btn_penalty = ctk.CTkButton(self.table_frame, text="Apply Penalty",
                                           command=lambda b=book: self.apply_penalty(b))
                btn_penalty.grid(row=row_idx, column=5, padx=5, pady=5)

        threading.Thread(target=fetch_overdue, daemon=True).start()

    def apply_penalty(self, book):
        # Placeholder for penalty application logic
        messagebox.showinfo("Penalty Applied", f"Penalty applied to {book['borrower']} for '{book['book_title']}'.")

# User Book History Page
class UserHistoryPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)

        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(self, text="User Book History", font=ctk.CTkFont(size=20, weight="bold"))
        title.grid(row=0, column=0, sticky="w", padx=20, pady=(20, 10))

        search_frame = ctk.CTkFrame(self)
        search_frame.grid(row=1, column=0, sticky="ew", padx=20)
        search_frame.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(search_frame, text="User ID:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.entry_user_id = ctk.CTkEntry(search_frame)
        self.entry_user_id.grid(row=0, column=1, sticky="ew", padx=5, pady=5)

        self.btn_search = ctk.CTkButton(search_frame, text="Search", command=self.search_history)
        self.btn_search.grid(row=0, column=2, padx=5, pady=5)

        self.history_frame = ctk.CTkScrollableFrame(self)
        self.history_frame.grid(row=2, column=0, sticky="nsew", padx=20, pady=10)

    def search_history(self):
        user_id = self.entry_user_id.get().strip()
        if not user_id:
            messagebox.showwarning("Input Required", "Please enter a User ID.")
            return

        def fetch_history():
            history = api_get("users/history", params={"user_id": user_id})
            for widget in self.history_frame.winfo_children():
                widget.destroy()

            headers = ["Book Title", "Borrowed On", "Returned On"]
            for col, header in enumerate(headers):
                lbl = ctk.CTkLabel(self.history_frame, text=header, font=ctk.CTkFont(weight="bold"))
                lbl.grid(row=0, column=col, padx=5, pady=5)

            for row_idx, record in enumerate(history, start=1):
                ctk.CTkLabel(self.history_frame, text=record["book_title"]).grid(row=row_idx, column=0, padx=5, pady=5)
                ctk.CTkLabel(self.history_frame, text=record["borrowed_on"]).grid(row=row_idx, column=1, padx=5, pady=5)
                returned_on = record["returned_on"] if record["returned_on"] else "Not Returned"
                ctk.CTkLabel(self.history_frame, text=returned_on).grid(row=row_idx, column=2, padx=5, pady=5)

        threading.Thread(target=fetch_history, daemon=True).start()

# Inventory Overview Page
class InventoryPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(self, text="Inventory Overview", font=ctk.CTkFont(size=20, weight="bold"))
        title.grid(row=0, column=0, sticky="w", padx=20, pady=10)

        self.stats_frame = ctk.CTkFrame(self)
        self.stats_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)
        self.stats_frame.grid_columnconfigure((0,1,2), weight=1)

        self.labels = {}
        self.create_stats()

    def create_stats(self):
        self.labels["available"] = self.create_stat_card("Available Books", 0, 0)
        self.labels["issued"] = self.create_stat_card("Issued Books", 0, 1)
        self.labels["reserved"] = self.create_stat_card("Reserved Books", 0, 2)

    def create_stat_card(self, title, value, column):
        frame = ctk.CTkFrame(self.stats_frame, corner_radius=10)
        frame.grid(row=0, column=column, padx=15, pady=20, sticky="nsew")

        lbl_title = ctk.CTkLabel(frame, text=title, font=ctk.CTkFont(size=18, weight="bold"))
        lbl_title.pack(pady=(20, 10))

        lbl_value = ctk.CTkLabel(frame, text=str(value), font=ctk.CTkFont(size=36, weight="bold"), text_color="#2196F3")
        lbl_value.pack(pady=(0, 20))

        return lbl_value

    def refresh(self):
        def fetch_inventory():
            inventory = api_get("inventory")
            self.labels["available"].configure(text=str(inventory.get("available", 0)))
            self.labels["issued"].configure(text=str(inventory.get("issued", 0)))
            self.labels["reserved"].configure(text=str(inventory.get("reserved", 0)))

        threading.Thread(target=fetch_inventory, daemon=True).start()

# Notifications Page
class NotificationsPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(self, text="Notifications", font=ctk.CTkFont(size=20, weight="bold"))
        title.grid(row=0, column=0, sticky="w", padx=20, pady=10)

        self.notifications_frame = ctk.CTkScrollableFrame(self)
        self.notifications_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)

    def refresh(self):
        def fetch_notifications():
            notifications = api_get("notifications")
            for widget in self.notifications_frame.winfo_children():
                widget.destroy()

            if not notifications:
                ctk.CTkLabel(self.notifications_frame, text="No notifications.", font=ctk.CTkFont(size=14)).pack(pady=20)
                return

            for note in notifications:
                ctk.CTkLabel(self.notifications_frame, text=note["message"], wraplength=800, justify="left").pack(anchor="w", pady=5, padx=10)

        threading.Thread(target=fetch_notifications, daemon=True).start()

if __name__ == "__main__":
    app = LibraryAdminApp()
    app.mainloop()