import tkinter as tk
from tkinter import messagebox
import json
import os

DATA_FILE = "tasks.json"

class TaskManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("My Task Manager")
        self.root.geometry("400x500")
        self.root.configure(padx=10, pady=10)

        self.tasks = []
        self.load_tasks()

        self.setup_ui()
        self.refresh_task_list()

    def setup_ui(self):
        # Top Frame: Input and Add button
        input_frame = tk.Frame(self.root)
        input_frame.pack(fill=tk.X, pady=(0, 10))

        self.task_entry = tk.Entry(input_frame, font=("Arial", 12))
        self.task_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.task_entry.bind("<Return>", lambda event: self.add_task()) # Press Enter to add

        add_btn = tk.Button(input_frame, text="Add Task", command=self.add_task, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
        add_btn.pack(side=tk.RIGHT)

        # Middle Frame: List of tasks
        list_frame = tk.Frame(self.root)
        list_frame.pack(fill=tk.BOTH, expand=True)

        self.task_listbox = tk.Listbox(list_frame, font=("Arial", 12), selectmode=tk.SINGLE, activestyle="none")
        self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.task_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.task_listbox.config(yscrollcommand=scrollbar.set)

        # Bottom Frame: Action buttons
        action_frame = tk.Frame(self.root)
        action_frame.pack(fill=tk.X, pady=(10, 0))

        toggle_btn = tk.Button(action_frame, text="Toggle Complete", command=self.toggle_task, bg="#2196F3", fg="white")
        toggle_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))

        delete_btn = tk.Button(action_frame, text="Delete Task", command=self.delete_task, bg="#f44336", fg="white")
        delete_btn.pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=(5, 0))

    def load_tasks(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r") as f:
                    self.tasks = json.load(f)
            except json.JSONDecodeError:
                self.tasks = []

    def save_tasks(self):
        with open(DATA_FILE, "w") as f:
            json.dump(self.tasks, f, indent=4)

    def add_task(self):
        title = self.task_entry.get().strip()
        if title:
            self.tasks.append({"title": title, "done": False})
            self.task_entry.delete(0, tk.END)
            self.save_tasks()
            self.refresh_task_list()
        else:
            messagebox.showwarning("Warning", "Task cannot be empty.")

    def refresh_task_list(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            display_text = f"[✓] {task['title']}" if task["done"] else f"[ ] {task['title']}"
            self.task_listbox.insert(tk.END, display_text)
            
            # Gray out completed tasks
            if task["done"]:
                self.task_listbox.itemconfig(tk.END, fg="gray")
            else:
                self.task_listbox.itemconfig(tk.END, fg="black")

    def get_selected_index(self):
        selection = self.task_listbox.curselection()
        if not selection:
            messagebox.showinfo("Info", "Please select a task first.")
            return None
        return selection[0]

    def toggle_task(self):
        index = self.get_selected_index()
        if index is not None:
            self.tasks[index]["done"] = not self.tasks[index]["done"]
            self.save_tasks()
            self.refresh_task_list()
            # Keep the item selected after toggling
            self.task_listbox.selection_set(index)

    def delete_task(self):
        index = self.get_selected_index()
        if index is not None:
            # Ask for confirmation
            if messagebox.askyesno("Confirm", "Are you sure you want to delete this task?"):
                del self.tasks[index]
                self.save_tasks()
                self.refresh_task_list()

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerApp(root)
    root.mainloop()

    