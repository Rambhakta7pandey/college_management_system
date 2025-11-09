import customtkinter as ctk
import requests

API_URL = "http://localhost:8000/api/items/"

class CRUDApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("DRF + CustomTkinter CRUD")
        self.geometry("600x600")

        # Input Fields
        self.name_entry = ctk.CTkEntry(self, placeholder_text="Name")
        self.name_entry.pack(pady=5)

        self.desc_entry = ctk.CTkEntry(self, placeholder_text="Description")
        self.desc_entry.pack(pady=5)

        self.id_entry = ctk.CTkEntry(self, placeholder_text="Item ID (for update/delete)")
        self.id_entry.pack(pady=5)

        # Buttons
        ctk.CTkButton(self, text="Create (POST)", command=self.create_item).pack(pady=5)
        ctk.CTkButton(self, text="Read (GET)", command=self.read_items).pack(pady=5)
        ctk.CTkButton(self, text="Update (PUT)", command=self.update_item).pack(pady=5)
        ctk.CTkButton(self, text="Delete (DELETE)", command=self.delete_item).pack(pady=5)

        # Output Display
        self.output = ctk.CTkTextbox(self, width=500, height=300)
        self.output.pack(pady=10)

    def create_item(self):
        data = {
            "name": self.name_entry.get(),
            "description": self.desc_entry.get()
        }
        try:
            r = requests.post(API_URL, json=data)
            self.output.insert("end", f"Created: {r.json()}\n")
        except Exception as e:
            self.output.insert("end", f"Error: {e}\n")

    def read_items(self):
        try:
            r = requests.get(API_URL)
            self.output.delete("1.0", "end")
            for item in r.json():
                self.output.insert("end", f"{item['id']} - {item['name']}: {item['description']}\n")
        except Exception as e:
            self.output.insert("end", f"Error: {e}\n")

    def update_item(self):
        item_id = self.id_entry.get()
        if not item_id:
            self.output.insert("end", "Item ID required for update.\n")
            return

        data = {
            "name": self.name_entry.get(),
            "description": self.desc_entry.get()
        }
        try:
            r = requests.put(f"{API_URL}{item_id}/", json=data)
            self.output.insert("end", f"Updated: {r.json()}\n")
        except Exception as e:
            self.output.insert("end", f"Error: {e}\n")

    def delete_item(self):
        item_id = self.id_entry.get()
        if not item_id:
            self.output.insert("end", "Item ID required for deletion.\n")
            return

        try:
            r = requests.delete(f"{API_URL}{item_id}/")
            if r.status_code == 204:
                self.output.insert("end", f"Deleted item {item_id}\n")
            else:
                self.output.insert("end", f"Delete failed: {r.status_code}\n")
        except Exception as e:
            self.output.insert("end", f"Error: {e}\n")

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    app = CRUDApp()
    app.mainloop()
