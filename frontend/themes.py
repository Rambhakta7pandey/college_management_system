import json
import os

CONFIG_FILE = 'config.json'
AVAILABLE_THEMES = ['light', 'dark', 'blue', 'green']

def load_theme():
    if not os.path.exists(CONFIG_FILE):
        return 'light'  # default theme
    with open(CONFIG_FILE, 'r') as f:
        data = json.load(f)
        return data.get('theme', 'light')

def save_theme(theme):
    with open(CONFIG_FILE, 'w') as f:
        json.dump({'theme': theme}, f)

def choose_theme():
    print("\nAvailable themes:")
    for idx, theme in enumerate(AVAILABLE_THEMES, 1):
        print(f"{idx}. {theme}")
    choice = input("Enter number to choose a theme or press Enter to keep current: ")
    if choice.isdigit() and 1 <= int(choice) <= len(AVAILABLE_THEMES):
        return AVAILABLE_THEMES[int(choice) - 1]
    else:
        print("No change to theme.")
        return None

def main():
    current_theme = load_theme()
    print(f"Current theme: {current_theme}")
    
    new_theme = choose_theme()
    if new_theme and new_theme != current_theme:
        save_theme(new_theme)
        print(f"Theme updated to: {new_theme}")
    else:
        print(f"Using theme: {current_theme}")

if __name__ == "__main__":
    main()
