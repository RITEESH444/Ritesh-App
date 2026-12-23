
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from pathlib import Path
import math
import json
import os
import sys

APP_TITLE = "CGPA & SGPA Calculator"
HISTORY_FILENAME = "calculation_history.json"

# Store application data in a permanent Windows user-data folder.
LOCAL_APP_DATA = Path(
    os.environ.get(
        "LOCALAPPDATA",
        str(Path.home() / "AppData" / "Local")
    )
)

APP_DATA_DIR = (
    LOCAL_APP_DATA
    / "RiteshApp"
    / "CGPA_SGPA_Calculator"
)

HISTORY_FILE = APP_DATA_DIR / HISTORY_FILENAME


class CalculatorApp:

    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("1000x750")
        self.root.minsize(800, 650)
        self.root.configure(bg="#f3f6fc")

        self.sgpa_rows = []
        self.cgpa_rows = []
        self.history = []

        self.setup_style()
        self.load_history()
        self.create_header()
        self.create_tabs()

        for _ in range(3):
            self.add_sgpa_row()
            self.add_cgpa_row()

        self.refresh_history()

    # ---------------- STYLE ----------------

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TNotebook",
            background="#f3f6fc",
            borderwidth=0
        )

        style.configure(
            "TNotebook.Tab",
            padding=(20, 11),
            font=("Segoe UI", 10, "bold"),
            background="#e5eaf4",
            foreground="#344054"
        )

        style.map(
            "TNotebook.Tab",
            background=[("selected", "#ffffff")],
            foreground=[("selected", "#2457d6")]
        )

        style.configure(
            "TFrame",
            background="#ffffff"
        )

        style.configure(
            "TLabel",
            background="#ffffff",
            foreground="#202b3c",
            font=("Segoe UI", 10)
        )

        style.configure(
            "Heading.TLabel",
            font=("Segoe UI", 17, "bold"),
            foreground="#172b4d"
        )

        style.configure(
            "Subheading.TLabel",
            font=("Segoe UI", 10),
            foreground="#667085"
        )

        style.configure(
            "Primary.TButton",
            font=("Segoe UI", 10, "bold"),
            padding=(15, 9),
            background="#2457d6",
            foreground="white"
        )

        style.map(
            "Primary.TButton",
            background=[("active", "#1947b8")]
        )

        style.configure(
            "Secondary.TButton",
            font=("Segoe UI", 10),
            padding=(12, 8)
        )

    # ---------------- HEADER ----------------

    def create_header(self):
        header = tk.Frame(self.root, bg="#172b4d", height=115)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="CGPA & SGPA CALCULATOR",
            font=("Segoe UI", 23, "bold"),
            bg="#172b4d",
            fg="white"
        ).pack(pady=(20, 3))

        tk.Label(
            header,
            text="Student Academic Performance Calculator  |  Version 4.0",
            font=("Segoe UI", 10),
            bg="#172b4d",
            fg="#cbd5e1"
        ).pack()

    # ---------------- TABS ----------------

    def create_tabs(self):
        container = tk.Frame(
            self.root,
            bg="#f3f6fc",
            padx=18,
            pady=15
        )
        container.pack(fill="both", expand=True)

        self.notebook = ttk.Notebook(container)
        self.notebook.pack(fill="both", expand=True)

        self.sgpa_tab = ttk.Frame(self.notebook)
        self.cgpa_tab = ttk.Frame(self.notebook)
        self.history_tab = ttk.Frame(self.notebook)

        self.notebook.add(self.sgpa_tab, text="  SGPA Calculator  ")
        self.notebook.add(self.cgpa_tab, text="  CGPA Calculator  ")
        self.notebook.add(self.history_tab, text="  History  ")

        self.create_sgpa_tab()
        self.create_cgpa_tab()
        self.create_history_tab()

    # ---------------- COMMON FUNCTIONS ----------------

    def create_heading(self, parent, title, description):
        ttk.Label(
            parent,
            text=title,
            style="Heading.TLabel"
        ).pack(anchor="w", pady=(5, 3))

        ttk.Label(
            parent,
            text=description,
            style="Subheading.TLabel"
        ).pack(anchor="w", pady=(0, 15))

    def create_result_box(self, parent):
        frame = tk.Frame(
            parent,
            bg="#edf3ff",
            highlightbackground="#d5e2ff",
            highlightthickness=1,
            padx=15,
            pady=14
        )
        frame.pack(fill="x", pady=12)

        label = tk.Label(
            frame,
            text="Your result will appear here",
            font=("Segoe UI", 13, "bold"),
            bg="#edf3ff",
            fg="#2457d6",
            justify="center"
        )
        label.pack()

        return label

    @staticmethod
    def parse_number(value, field_name):
        try:
            number = float(value)
        except (ValueError, TypeError):
            raise ValueError(
                f"Enter a valid number for {field_name}."
            )

        if not math.isfinite(number):
            raise ValueError(
                f"{field_name} must be a finite number."
            )

        return number

    # ---------------- SGPA CALCULATOR ----------------

    def create_sgpa_tab(self):
        main = ttk.Frame(self.sgpa_tab, padding=15)
        main.pack(fill="both", expand=True)

        self.create_heading(
            main,
            "SGPA Calculator",
            "Enter subject credits and grade points."
        )

        headings = tk.Frame(main, bg="#e9eef8")
        headings.pack(fill="x", pady=(0, 8))

        for text, width in [
            ("SUBJECT", 16),
            ("CREDITS", 13),
            ("GRADE POINT", 15)
        ]:
            tk.Label(
                headings,
                text=text,
                font=("Segoe UI", 9, "bold"),
                bg="#e9eef8",
                fg="#344054",
                width=width,
                pady=10
            ).pack(side="left", padx=5)

        self.sgpa_rows_container = ttk.Frame(main)
        self.sgpa_rows_container.pack(fill="both", expand=True)

        controls = ttk.Frame(main)
        controls.pack(fill="x", pady=10)

        ttk.Button(
            controls,
            text="+ Add Subject",
            command=self.add_sgpa_row
        ).pack(side="left")

        ttk.Button(
            controls,
            text="Reset",
            command=self.reset_sgpa
        ).pack(side="right")

        ttk.Button(
            controls,
            text="Calculate SGPA",
            style="Primary.TButton",
            command=self.calculate_sgpa
        ).pack(side="right", padx=8)

        self.sgpa_result = self.create_result_box(main)

    def add_sgpa_row(self):
        number = len(self.sgpa_rows) + 1

        row = ttk.Frame(
            self.sgpa_rows_container,
            padding=(0, 4)
        )
        row.pack(fill="x")

        subject = ttk.Entry(row, width=19)
        credits = ttk.Entry(row, width=15)
        grade = ttk.Entry(row, width=17)

        subject.insert(0, f"Subject {number}")

        subject.pack(side="left", padx=5, fill="x", expand=True)
        credits.pack(side="left", padx=5)
        grade.pack(side="left", padx=5)

        ttk.Button(
            row,
            text="Remove",
            command=lambda: self.remove_sgpa_row(row)
        ).pack(side="left", padx=5)

        self.sgpa_rows.append((row, subject, credits, grade))

    def remove_sgpa_row(self, row):
        if len(self.sgpa_rows) <= 1:
            messagebox.showwarning(
                "Warning",
                "At least one subject is required."
            )
            return

        for item in self.sgpa_rows:
            if item[0] == row:
                self.sgpa_rows.remove(item)
                row.destroy()
                break

    def calculate_sgpa(self):
        try:
            total_credits = 0
            total_points = 0

            if not self.sgpa_rows:
                raise ValueError("Add at least one subject.")

            subjects = []

            for index, (_, subject, credits, grade) in enumerate(
                self.sgpa_rows, 1
            ):
                name = subject.get().strip() or f"Subject {index}"

                c = self.parse_number(
                    credits.get(), f"Credits for {name}"
                )
                g = self.parse_number(
                    grade.get(), f"Grade point for {name}"
                )

                if c <= 0:
                    raise ValueError(
                        f"Credits for {name} must be greater than zero."
                    )

                if not 0 <= g <= 10:
                    raise ValueError(
                        f"Grade point for {name} must be between 0 and 10."
                    )

                total_credits += c
                total_points += c * g

                subjects.append({
                    "subject": name,
                    "credits": c,
                    "grade_point": g
                })

            result = total_points / total_credits

            self.sgpa_result.config(
                text=(
                    f"SGPA: {result:.2f}\n"
                    f"Total Credits: {total_credits:g}  |  "
                    f"Total Points: {total_points:.2f}"
                )
            )

            self.add_history(
                "SGPA",
                result,
                total_credits,
                total_points,
                subjects
            )

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    def reset_sgpa(self):
        for row, *_ in self.sgpa_rows:
            row.destroy()

        self.sgpa_rows.clear()

        for _ in range(3):
            self.add_sgpa_row()

        self.sgpa_result.config(
            text="Your result will appear here"
        )

    # ---------------- CGPA CALCULATOR ----------------

    def create_cgpa_tab(self):
        main = ttk.Frame(self.cgpa_tab, padding=15)
        main.pack(fill="both", expand=True)

        self.create_heading(
            main,
            "CGPA Calculator",
            "Enter each semester's SGPA and total credits."
        )

        headings = tk.Frame(main, bg="#e9eef8")
        headings.pack(fill="x", pady=(0, 8))

        for text, width in [
            ("SEMESTER", 18),
            ("SGPA", 15),
            ("TOTAL CREDITS", 18)
        ]:
            tk.Label(
                headings,
                text=text,
                font=("Segoe UI", 9, "bold"),
                bg="#e9eef8",
                fg="#344054",
                width=width,
                pady=10
            ).pack(side="left", padx=5)

        self.cgpa_rows_container = ttk.Frame(main)
        self.cgpa_rows_container.pack(fill="both", expand=True)

        controls = ttk.Frame(main)
        controls.pack(fill="x", pady=10)

        ttk.Button(
            controls,
            text="+ Add Semester",
            command=self.add_cgpa_row
        ).pack(side="left")

        ttk.Button(
            controls,
            text="Reset",
            command=self.reset_cgpa
        ).pack(side="right")

        ttk.Button(
            controls,
            text="Calculate CGPA",
            style="Primary.TButton",
            command=self.calculate_cgpa
        ).pack(side="right", padx=8)

        self.cgpa_result = self.create_result_box(main)

    def add_cgpa_row(self):
        number = len(self.cgpa_rows) + 1

        row = ttk.Frame(
            self.cgpa_rows_container,
            padding=(0, 4)
        )
        row.pack(fill="x")

        semester = ttk.Entry(row, width=22)
        sgpa = ttk.Entry(row, width=17)
        credits = ttk.Entry(row, width=20)

        semester.insert(0, f"Semester {number}")

        semester.pack(side="left", padx=5, fill="x", expand=True)
        sgpa.pack(side="left", padx=5)
        credits.pack(side="left", padx=5)

        ttk.Button(
            row,
            text="Remove",
            command=lambda: self.remove_cgpa_row(row)
        ).pack(side="left", padx=5)

        self.cgpa_rows.append(
            (row, semester, sgpa, credits)
        )

    def remove_cgpa_row(self, row):
        if len(self.cgpa_rows) <= 1:
            messagebox.showwarning(
                "Warning",
                "At least one semester is required."
            )
            return

        for item in self.cgpa_rows:
            if item[0] == row:
                self.cgpa_rows.remove(item)
                row.destroy()
                break

    def calculate_cgpa(self):
        try:
            total_credits = 0
            total_points = 0

            if not self.cgpa_rows:
                raise ValueError("Add at least one semester.")

            semesters = []

            for index, (_, semester, sgpa, credits) in enumerate(
                self.cgpa_rows, 1
            ):
                name = semester.get().strip() or f"Semester {index}"

                s = self.parse_number(
                    sgpa.get(), f"SGPA for {name}"
                )
                c = self.parse_number(
                    credits.get(), f"Credits for {name}"
                )

                if not 0 <= s <= 10:
                    raise ValueError(
                        f"SGPA for {name} must be between 0 and 10."
                    )

                if c <= 0:
                    raise ValueError(
                        f"Credits for {name} must be greater than zero."
                    )

                total_credits += c
                total_points += s * c

                semesters.append({
                    "semester": name,
                    "sgpa": s,
                    "credits": c
                })

            result = total_points / total_credits

            self.cgpa_result.config(
                text=(
                    f"CGPA: {result:.2f}\n"
                    f"Total Credits: {total_credits:g}  |  "
                    f"Total Points: {total_points:.2f}"
                )
            )

            self.add_history(
                "CGPA",
                result,
                total_credits,
                total_points,
                semesters
            )

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    def reset_cgpa(self):
        for row, *_ in self.cgpa_rows:
            row.destroy()

        self.cgpa_rows.clear()

        for _ in range(3):
            self.add_cgpa_row()

        self.cgpa_result.config(
            text="Your result will appear here"
        )

    # ---------------- HISTORY ----------------

    def create_history_tab(self):
        main = ttk.Frame(self.history_tab, padding=15)
        main.pack(fill="both", expand=True)

        self.create_heading(
            main,
            "Calculation History",
            "Your previous SGPA and CGPA calculations are saved here."
        )

        columns = (
            "date",
            "type",
            "result",
            "credits",
            "points"
        )

        self.history_table = ttk.Treeview(
            main,
            columns=columns,
            show="headings",
            height=15
        )

        headings = {
            "date": "DATE & TIME",
            "type": "TYPE",
            "result": "RESULT",
            "credits": "TOTAL CREDITS",
            "points": "TOTAL POINTS"
        }

        widths = {
            "date": 190,
            "type": 90,
            "result": 100,
            "credits": 120,
            "points": 120
        }

        for column in columns:
            self.history_table.heading(
                column,
                text=headings[column]
            )
            self.history_table.column(
                column,
                width=widths[column],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            main,
            orient="vertical",
            command=self.history_table.yview
        )

        self.history_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.history_table.pack(
            side="left",
            fill="both",
            expand=True,
            pady=10
        )

        scrollbar.pack(side="right", fill="y", pady=10)

        bottom = ttk.Frame(main)
        bottom.pack(fill="x", pady=10)

        ttk.Button(
            bottom,
            text="Refresh History",
            command=self.refresh_history
        ).pack(side="left")

        ttk.Button(
            bottom,
            text="Clear History",
            command=self.clear_history
        ).pack(side="right")

    def add_history(
        self,
        calculation_type,
        result,
        credits,
        points,
        details
    ):
        entry = {
            "date": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),
            "type": calculation_type,
            "result": round(result, 2),
            "credits": credits,
            "points": points,
            "details": details
        }

        self.history.insert(0, entry)
        self.save_history()
        self.refresh_history()

    def refresh_history(self):
        for item in self.history_table.get_children():
            self.history_table.delete(item)

        for entry in self.history:
            self.history_table.insert(
                "",
                "end",
                values=(
                    entry["date"],
                    entry["type"],
                    f'{entry["result"]:.2f}',
                    f'{entry["credits"]:g}',
                    f'{entry["points"]:.2f}'
                )
            )

    def clear_history(self):
        if not self.history:
            messagebox.showinfo(
                "History",
                "There is no history to clear."
            )
            return

        confirm = messagebox.askyesno(
            "Clear History",
            "Are you sure you want to delete all calculation history?"
        )

        if confirm:
            self.history.clear()
            self.save_history()
            self.refresh_history()

            messagebox.showinfo(
                "History",
                "Calculation history cleared successfully."
            )

    # ---------------- HISTORY STORAGE ----------------

    def save_history(self):
        try:
            APP_DATA_DIR.mkdir(parents=True, exist_ok=True)

            with open(HISTORY_FILE, "w", encoding="utf-8") as file:
                json.dump(
                    self.history,
                    file,
                    indent=4
                )

        except (OSError, TypeError) as error:
            messagebox.showerror(
                "Save Error",
                f"Could not save history:\n{error}"
            )

    def load_history(self):
        self.history = []

        # First, check the new permanent storage location.
        if HISTORY_FILE.exists():
            try:
                with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                    loaded = json.load(file)

                if isinstance(loaded, list):
                    self.history = loaded

                return

            except (OSError, json.JSONDecodeError):
                self.history = []
                return

        # If the new file does not exist, look for the old file.
        if getattr(sys, "frozen", False):
            application_folder = Path(sys.executable).resolve().parent
        else:
            application_folder = Path(__file__).resolve().parent

        possible_old_locations = [
            application_folder / HISTORY_FILENAME,
            Path.cwd() / HISTORY_FILENAME
        ]

        checked_locations = set()

        for old_file in possible_old_locations:
            old_file = old_file.resolve()

            if old_file in checked_locations:
                continue

            checked_locations.add(old_file)

            if not old_file.is_file():
                continue

            try:
                with open(old_file, "r", encoding="utf-8") as file:
                    loaded = json.load(file)

                if isinstance(loaded, list):
                    self.history = loaded
                    self.save_history()
                    return

            except (OSError, json.JSONDecodeError):
                continue


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
