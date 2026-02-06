import tkinter as tk
from tkinter import messagebox
from file_system import FileSystem

class FileSystemGUI:
    def __init__(self, root):
        self.fs = FileSystem()
        self.root = root
        self.root.title("File Directory Structure Simulator")
        self.root.geometry("800x600")
        
        # Modern dark color palette
        self.colors = {
            'bg_primary': '#0d1117',      # Deep dark background
            'bg_secondary': '#161b22',    # Slightly lighter dark
            'bg_tertiary': '#1c2128',     # Card/container background
            'accent_blue': '#58a6ff',     # Bright blue accent
            'accent_purple': '#bc8cff',   # Purple accent
            'accent_green': '#3fb950',    # Success green
            'accent_red': '#f85149',      # Error red
            'text_primary': '#e6edf3',    # Primary text
            'text_secondary': '#8b949e',  # Secondary text
            'border': '#30363d',          # Border color
            'hover': '#21262d'            # Hover state
        }
        
        self.root.configure(bg=self.colors['bg_primary'])
        self.create_widgets()

    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg=self.colors['bg_primary'])
        header_frame.pack(fill=tk.X, padx=20, pady=(20, 10))
        
        title = tk.Label(
            header_frame,
            text="📁 File System Manager",
            font=("Segoe UI", 24, "bold"),
            fg=self.colors['accent_blue'],
            bg=self.colors['bg_primary']
        )
        title.pack()
        
        subtitle = tk.Label(
            header_frame,
            text="Directory Structure Simulator",
            font=("Segoe UI", 10),
            fg=self.colors['text_secondary'],
            bg=self.colors['bg_primary']
        )
        subtitle.pack()

        # Input container
        input_container = tk.Frame(self.root, bg=self.colors['bg_tertiary'], relief=tk.FLAT)
        input_container.pack(fill=tk.X, padx=20, pady=10)
        
        input_frame = tk.Frame(input_container, bg=self.colors['bg_tertiary'])
        input_frame.pack(padx=20, pady=20)

        # Styled labels and entries
        fields = [
            ("Parent Directory", "parent_entry"),
            ("Directory Name", "dir_entry"),
            ("File Name", "file_entry")
        ]
        
        for i, (label_text, entry_name) in enumerate(fields):
            label = tk.Label(
                input_frame,
                text=label_text,
                font=("Segoe UI", 10),
                fg=self.colors['text_secondary'],
                bg=self.colors['bg_tertiary'],
                anchor='w'
            )
            label.grid(row=i, column=0, padx=(0, 15), pady=8, sticky='w')
            
            entry = tk.Entry(
                input_frame,
                font=("Segoe UI", 11),
                bg=self.colors['bg_secondary'],
                fg=self.colors['text_primary'],
                insertbackground=self.colors['accent_blue'],
                relief=tk.FLAT,
                bd=0,
                highlightthickness=2,
                highlightbackground=self.colors['border'],
                highlightcolor=self.colors['accent_blue']
            )
            entry.grid(row=i, column=1, padx=5, pady=8, ipadx=10, ipady=8, sticky='ew')
            setattr(self, entry_name, entry)
        
        input_frame.columnconfigure(1, weight=1)

        # Button container
        btn_container = tk.Frame(self.root, bg=self.colors['bg_primary'])
        btn_container.pack(fill=tk.X, padx=20, pady=10)
        
        btn_frame = tk.Frame(btn_container, bg=self.colors['bg_primary'])
        btn_frame.pack()

        # Button configurations
        buttons = [
            ("Create Directory", self.create_directory, self.colors['accent_blue']),
            ("Create File", self.create_file, self.colors['accent_green']),
            ("Delete File", self.delete_file, self.colors['accent_red']),
            ("Delete Directory", self.delete_directory, self.colors['accent_red']),
            ("Search File", self.search_file, self.colors['accent_purple']),
            ("Display Structure", self.display_structure, self.colors['accent_blue'])
        ]

        for i, (text, command, color) in enumerate(buttons):
            btn = tk.Button(
                btn_frame,
                text=text,
                command=command,
                font=("Segoe UI", 10, "bold"),
                fg='white',
                bg=color,
                activebackground=self._lighten_color(color),
                activeforeground='white',
                relief=tk.FLAT,
                bd=0,
                padx=20,
                pady=10,
                cursor='hand2'
            )
            btn.grid(row=i // 3, column=i % 3, padx=5, pady=5, sticky='ew')
            
            # Hover effects
            btn.bind('<Enter>', lambda e, b=btn, c=color: b.configure(bg=self._lighten_color(c)))
            btn.bind('<Leave>', lambda e, b=btn, c=color: b.configure(bg=c))
        
        for i in range(3):
            btn_frame.columnconfigure(i, weight=1)

        # Output container
        output_container = tk.Frame(self.root, bg=self.colors['bg_tertiary'])
        output_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=(10, 20))
        
        output_label = tk.Label(
            output_container,
            text="Directory Structure",
            font=("Segoe UI", 11, "bold"),
            fg=self.colors['text_primary'],
            bg=self.colors['bg_tertiary'],
            anchor='w'
        )
        output_label.pack(fill=tk.X, padx=15, pady=(15, 5))

        # Scrollbar
        scrollbar = tk.Scrollbar(output_container, bg=self.colors['bg_secondary'])
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 15), pady=(0, 15))

        self.output = tk.Text(
            output_container,
            font=("Consolas", 10),
            bg=self.colors['bg_secondary'],
            fg=self.colors['text_primary'],
            insertbackground=self.colors['accent_blue'],
            relief=tk.FLAT,
            bd=0,
            padx=15,
            pady=10,
            yscrollcommand=scrollbar.set,
            selectbackground=self.colors['accent_blue'],
            selectforeground='white'
        )
        self.output.pack(fill=tk.BOTH, expand=True, padx=(15, 0), pady=(0, 15))
        scrollbar.config(command=self.output.yview)

    def _lighten_color(self, color):
        """Lighten a hex color for hover effects"""
        color = color.lstrip('#')
        rgb = tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
        lighter = tuple(min(255, int(c * 1.2)) for c in rgb)
        return f'#{lighter[0]:02x}{lighter[1]:02x}{lighter[2]:02x}'

    def clear_output(self):
        self.output.delete(1.0, tk.END)

    def create_directory(self):
        parent = self.parent_entry.get()
        name = self.dir_entry.get()
        if parent and name:
            self.fs.create_directory(parent, name)
            self._show_success("Directory created successfully.")
        else:
            self._show_error("Please fill required fields.")

    def create_file(self):
        dir_name = self.dir_entry.get()
        file_name = self.file_entry.get()
        if dir_name and file_name:
            self.fs.create_file(dir_name, file_name)
            self._show_success("File created successfully.")
        else:
            self._show_error("Please fill required fields.")

    def delete_file(self):
        dir_name = self.dir_entry.get()
        file_name = self.file_entry.get()
        if dir_name and file_name:
            self.fs.delete_file(dir_name, file_name)
            self._show_success("File deleted successfully.")
        else:
            self._show_error("Please fill required fields.")

    def delete_directory(self):
        dir_name = self.dir_entry.get()
        if dir_name:
            self.fs.delete_directory(dir_name)
            self._show_success("Directory deleted successfully.")
        else:
            self._show_error("Directory name required.")

    def search_file(self):
        self.clear_output()
        file_name = self.file_entry.get()
        if not file_name:
            self._show_error("File name required.")
            return

        stack = [self.fs.root]
        while stack:
            current = stack.pop()
            if file_name in current.files:
                self.output.insert(tk.END, f"✓ File found in directory: {current.name}\n", 'success')
                self.output.tag_config('success', foreground=self.colors['accent_green'])
                return
            stack.extend(current.subdirectories)

        self.output.insert(tk.END, "✗ File not found.\n", 'error')
        self.output.tag_config('error', foreground=self.colors['accent_red'])

    def display_structure(self):
        self.clear_output()
        self.display_helper(self.fs.root, 0)

    def display_helper(self, directory, level):
        indent = "  " * level
        self.output.insert(tk.END, f"{indent}📁 {directory.name}\n", 'directory')
        self.output.tag_config('directory', foreground=self.colors['accent_blue'])
        
        for file in directory.files:
            self.output.insert(tk.END, f"{indent}  📄 {file}\n", 'file')
            self.output.tag_config('file', foreground=self.colors['text_secondary'])
        
        for sub in directory.subdirectories:
            self.display_helper(sub, level + 1)

    def _show_success(self, message):
        messagebox.showinfo("Success", message)

    def _show_error(self, message):
        messagebox.showerror("Error", message)


if __name__ == "__main__":
    root = tk.Tk()
    app = FileSystemGUI(root)
    root.mainloop()