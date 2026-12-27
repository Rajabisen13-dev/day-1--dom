import tkinter as tk
from tkinter import ttk, messagebox
from database import init_db, add_student, get_students, search_students, update_student, delete_student

class StudentManagementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("1000x650")
        self.root.minsize(850, 550)
        self.root.configure(bg="#f3f5f9")
        self.selected_id = None

        title = tk.Label(root, text="Student Management System", font=("Arial", 23, "bold"),
                         bg="#f3f5f9", fg="#202b46")
        title.pack(pady=(18, 12))

        form = tk.LabelFrame(root, text=" Student Details ", font=("Arial", 11, "bold"),
                             bg="white", padx=15, pady=12)
        form.pack(fill="x", padx=22, pady=8)

        self.name_var = tk.StringVar()
        self.age_var = tk.StringVar()
        self.course_var = tk.StringVar()
        self.email_var = tk.StringVar()
        fields = [("Name", self.name_var), ("Age", self.age_var),
                  ("Course", self.course_var), ("Email", self.email_var)]
        for i, (label, var) in enumerate(fields):
            tk.Label(form, text=label, bg="white", fg="#39445c",
                     font=("Arial", 10, "bold")).grid(row=0, column=i, sticky="w", padx=8)
            tk.Entry(form, textvariable=var, font=("Arial", 11), width=23,
                     relief="solid", bd=1).grid(row=1, column=i, padx=8, pady=7, ipady=6)

        actions = tk.Frame(form, bg="white")
        actions.grid(row=2, column=0, columnspan=4, pady=(8, 0))
        self.make_button(actions, "Add Student", self.add, "#2563eb").pack(side="left", padx=5)
        self.make_button(actions, "Update Selected", self.update, "#0f766e").pack(side="left", padx=5)
        self.make_button(actions, "Delete Selected", self.delete, "#dc2626").pack(side="left", padx=5)
        self.make_button(actions, "Clear", self.clear, "#64748b").pack(side="left", padx=5)

        search_frame = tk.Frame(root, bg="#f3f5f9")
        search_frame.pack(fill="x", padx=22, pady=(12, 5))
        tk.Label(search_frame, text="Search by name or course:", bg="#f3f5f9",
                 font=("Arial", 10, "bold"), fg="#39445c").pack(side="left")
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, width=30,
                                font=("Arial", 11), relief="solid", bd=1)
        search_entry.pack(side="left", padx=10, ipady=5)
        search_entry.bind("<KeyRelease>", lambda _event: self.refresh())
        self.make_button(search_frame, "Show All", self.show_all, "#475569").pack(side="left")

        table_frame = tk.Frame(root, bg="white")
        table_frame.pack(fill="both", expand=True, padx=22, pady=(5, 20))
        columns = ("id", "name", "age", "course", "email")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=13)
        headings = {"id": "ID", "name": "Name", "age": "Age", "course": "Course", "email": "Email"}
        widths = {"id": 60, "name": 190, "age": 80, "course": 180, "email": 300}
        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, width=widths[col], anchor="center")
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=8)
        scrollbar.pack(side="right", fill="y", padx=(0, 8), pady=8)
        self.tree.bind("<<TreeviewSelect>>", self.select_student)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", rowheight=30, font=("Arial", 10),
                        background="white", fieldbackground="white")
        style.configure("Treeview.Heading", font=("Arial", 10, "bold"),
                        background="#e8edf5", foreground="#202b46")
        self.refresh()

    def make_button(self, parent, text, command, color):
        return tk.Button(parent, text=text, command=command, bg=color, fg="white",
                         activebackground=color, activeforeground="white",
                         relief="flat", padx=13, pady=7, cursor="hand2",
                         font=("Arial", 9, "bold"))

    def values(self):
        name = self.name_var.get().strip()
        age_text = self.age_var.get().strip()
        course = self.course_var.get().strip()
        email = self.email_var.get().strip()
        if not name or not age_text or not course or not email:
            messagebox.showwarning("Missing details", "Please fill in all fields.")
            return None
        try:
            age = int(age_text)
            if age < 1 or age > 120:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Invalid age", "Enter a valid age between 1 and 120.")
            return None
        return name, age, course, email

    def add(self):
        data = self.values()
        if data:
            add_student(*data)
            self.clear()
            self.refresh()
            messagebox.showinfo("Success", "Student added successfully.")

    def update(self):
        if self.selected_id is None:
            messagebox.showwarning("Select student", "Select a student from the table first.")
            return
        data = self.values()
        if data:
            update_student(self.selected_id, *data)
            self.clear()
            self.refresh()
            messagebox.showinfo("Success", "Student updated successfully.")

    def delete(self):
        if self.selected_id is None:
            messagebox.showwarning("Select student", "Select a student from the table first.")
            return
        if messagebox.askyesno("Confirm delete", "Delete this student record?"):
            delete_student(self.selected_id)
            self.clear()
            self.refresh()

    def select_student(self, _event=None):
        selection = self.tree.selection()
        if not selection:
            return
        row = self.tree.item(selection[0], "values")
        self.selected_id = int(row[0])
        self.name_var.set(row[1])
        self.age_var.set(row[2])
        self.course_var.set(row[3])
        self.email_var.set(row[4])

    def clear(self):
        self.selected_id = None
        for var in (self.name_var, self.age_var, self.course_var, self.email_var):
            var.set("")
        for item in self.tree.selection():
            self.tree.selection_remove(item)

    def refresh(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        query = self.search_var.get().strip()
        rows = search_students(query) if query else get_students()
        for row in rows:
            self.tree.insert("", "end", values=row)

    def show_all(self):
        self.search_var.set("")
        self.refresh()

if __name__ == "__main__":
    init_db()
    root = tk.Tk()
    app = StudentManagementApp(root)
    root.mainloop()
