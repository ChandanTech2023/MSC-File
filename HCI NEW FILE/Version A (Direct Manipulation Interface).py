'''Design and implement a full-page word-processor (Python with tkinter is suggested) for editing a document. Evaluate whether its interface qualifies as a direct manipulation interface against Shneiderman's criteria. Build the program in two ways:
Version A (direct manipulation): the interface follows the criteria.
Version B (non-direct manipulation): the same functions are provided through a command-driven or dialog-driven interface'''

import tkinter as tk
from tkinter import filedialog, messagebox, font

class DirectManipulationWordProcessor:
    def __init__(self, root):
        self.root = root
        self.root.title("Version A: Direct Manipulation Word Processor")
        self.root.geometry("800x600")

        # --- Top Toolbar (Visual Representations of Actions) ---
        toolbar = tk.Frame(root, bd=1, relief=tk.RAISED, bg="#f0f0f0")
        toolbar.pack(side=tk.TOP, fill=tk.X)

        # Direct physical-style buttons for immediate actions
        tk.Button(toolbar, text="New", command=self.new_file, padx=10).pack(side=tk.LEFT, padx=2, pady=4)
        tk.Button(toolbar, text="Open", command=self.open_file, padx=10).pack(side=tk.LEFT, padx=2, pady=4)
        tk.Button(toolbar, text="Save", command=self.save_file, padx=10).pack(side=tk.LEFT, padx=2, pady=4)
        
        tk.Frame(toolbar, width=2, bg="#cccccc").pack(side=tk.LEFT, fill=tk.Y, padx=6, pady=4)

        tk.Button(toolbar, text="Bold (B)", font=("Arial", 10, "bold"), command=self.toggle_bold, padx=10).pack(side=tk.LEFT, padx=2, pady=4)
        tk.Button(toolbar, text="Italic (I)", font=("Arial", 10, "italic"), command=self.toggle_italic, padx=10).pack(side=tk.LEFT, padx=2, pady=4)
        tk.Button(toolbar, text="Clear All", command=self.clear_text, padx=10).pack(side=tk.LEFT, padx=2, pady=4)

        # --- Full-Page Document Area (Continuous Representation of Object of Interest) ---
        self.text_area = tk.Text(root, wrap=tk.WORD, font=("Arial", 12), undo=True, padx=20, pady=20)
        self.text_area.pack(expand=True, fill=tk.BOTH)

        # Configure formatting tags for immediate visual feedback
        self.bold_font = font.Font(self.text_area, self.text_area.cget("font"))
        self.bold_font.configure(weight="bold")
        self.text_area.tag_configure("BOLD", font=self.bold_font)

        self.italic_font = font.Font(self.text_area, self.text_area.cget("font"))
        self.italic_font.configure(slant="italic")
        self.text_area.tag_configure("ITALIC", font=self.italic_font)

        # --- Live Status Bar (Immediate Feedback) ---
        self.status_bar = tk.Label(root, text="Words: 0 | Characters: 0", anchor=tk.W, bg="#e8e8e8", padx=10)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        # Bind key release and mouse click to update status immediately
        self.text_area.bind("<KeyRelease>", self.update_status)
        self.text_area.bind("<ButtonRelease>", self.update_status)

    def new_file(self):
        self.text_area.delete(1.0, tk.END)
        self.update_status()

    def open_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
        if file_path:
            with open(file_path, "r", encoding="utf-8") as file:
                self.text_area.delete(1.0, tk.END)
                self.text_area.insert(1.0, file.read())
            self.update_status()

    def save_file(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])
        if file_path:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(self.text_area.get(1.0, tk.END))
            messagebox.showinfo("Saved", "Document saved successfully!")

    def toggle_bold(self):
        try:
            current_tags = self.text_area.tag_names("sel.first")
            if "BOLD" in current_tags:
                self.text_area.tag_remove("BOLD", "sel.first", "sel.last")
            else:
                self.text_area.tag_add("BOLD", "sel.first", "sel.last")
        except tk.TclError:
            messagebox.showwarning("Selection Required", "Please select text with your mouse first.")

    def toggle_italic(self):
        try:
            current_tags = self.text_area.tag_names("sel.first")
            if "ITALIC" in current_tags:
                self.text_area.tag_remove("ITALIC", "sel.first", "sel.last")
            else:
                self.text_area.tag_add("ITALIC", "sel.first", "sel.last")
        except tk.TclError:
            messagebox.showwarning("Selection Required", "Please select text with your mouse first.")

    def clear_text(self):
        self.text_area.delete(1.0, tk.END)
        self.update_status()

    def update_status(self, event=None):
        content = self.text_area.get(1.0, "end-1c")
        words = len(content.split())
        chars = len(content)
        self.status_bar.config(text=f"Words: {words} | Characters: {chars}")

if __name__ == "__main__":
    root = tk.Tk()
    app = DirectManipulationWordProcessor(root)
    root.mainloop()