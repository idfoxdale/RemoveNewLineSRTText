import os
import re
from tkinter import Tk, filedialog

def fix_text_file():
    # Hide the root tkinter window
    root = Tk()
    root.withdraw()

    # Prompt user to select a file
    file_path = filedialog.askopenfilename(
        title="Select a text file",
        filetypes=[("Text files", "*.txt")]
    )

    if not file_path:
        print("No file selected.")
        return

    # Read the file content
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()

    # Remove newlines and ensure space after periods
    text = text.replace('\n', ' ')
    text = re.sub(r'\.(?!\s)', '. ', text)
    text = re.sub(r'\s+', ' ', text)

    # Create new file path with '_nl_fixed' suffix
    base, ext = os.path.splitext(file_path)
    new_file_path = f"{base}_nl_fixed{ext}"

    # Write the cleaned text to the new file
    with open(new_file_path, 'w', encoding='utf-8') as f:
        f.write(text.strip())

    print(f"Fixed file saved as: {new_file_path}")

if __name__ == "__main__":
    fix_text_file()
