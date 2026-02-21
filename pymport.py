import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd
import os





class ImportyxApp:
    """
    GUI Wizard for importing data files.
    After completion, self.dataframe holds the imported pandas DataFrame.
    """

    def __init__(self, root):
        self.root = root
        self.root.title("Importyx - Table Data Import")
        self.root.geometry("1000x600")
        self.root.resizable(False, False)

        self.file_path = tk.StringVar()
        self.df = None              # temporary loaded dataframe
        self.dataframe = None       # final exported dataframe

        self.create_step1()

    # =====================================================
    # STEP 1 - FILE SELECTION
    # =====================================================

    def create_step1(self):
        self.clear_window()

        tk.Label(self.root, text="Select File to Import",
                 font=("Segoe UI", 12, "bold"),
                 fg="#1f4e79").pack(anchor="w", padx=20, pady=20)

        frame = tk.Frame(self.root)
        frame.pack(fill="x", padx=20, pady=20)

        tk.Label(frame, text="File Path:").grid(row=0, column=0, sticky="w")

        tk.Entry(frame, textvariable=self.file_path,
                 width=80).grid(row=0, column=1, padx=10)

        tk.Button(frame, text="Browse...",
                  command=self.browse_file).grid(row=0, column=2)

        bottom = tk.Frame(self.root)
        bottom.pack(side="bottom", fill="x", pady=20)

        tk.Button(bottom, text="Cancel",
                  command=self.cancel_import).pack(side="right", padx=10)

        tk.Button(bottom, text="Next >",
                  command=self.load_file).pack(side="right")

    def browse_file(self):
        file = filedialog.askopenfilename(
            filetypes=[
                ("All Supported", "*.csv *.json *.txt *.xlsx *.xls"),
                ("CSV Files", "*.csv"),
                ("JSON Files", "*.json"),
                ("Text Files", "*.txt"),
                ("Excel Files", "*.xlsx *.xls"),
            ]
        )
        if file:
            self.file_path.set(file)

    def load_file(self):
        path = self.file_path.get()

        if not path:
            messagebox.showwarning("Warning", "Please select a file first.")
            return

        try:
            ext = os.path.splitext(path)[1].lower()

            if ext == ".csv":
                self.df = pd.read_csv(path)
            elif ext == ".txt":
                self.df = pd.read_csv(path, delimiter="\t")
            elif ext == ".json":
                self.df = pd.read_json(path)
            elif ext in [".xlsx", ".xls"]:
                self.df = pd.read_excel(path)
            else:
                messagebox.showerror("Error", "Unsupported file type.")
                return

            self.create_step2()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # =====================================================
    # STEP 2 - PREVIEW
    # =====================================================

    def create_step2(self):
        self.clear_window()

        tk.Label(self.root, text="Preview Data",
                 font=("Segoe UI", 12, "bold"),
                 fg="#1f4e79").pack(anchor="w", padx=20, pady=20)

        preview_frame = tk.Frame(self.root)
        preview_frame.pack(fill="both", expand=True,
                           padx=20, pady=10)

        tree = ttk.Treeview(preview_frame)
        tree["columns"] = list(self.df.columns)
        tree["show"] = "headings"

        for col in self.df.columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)

        for _, row in self.df.head(50).iterrows():
            tree.insert("", "end", values=list(row))

        scroll_y = ttk.Scrollbar(preview_frame,
                                 orient="vertical",
                                 command=tree.yview)
        scroll_x = ttk.Scrollbar(preview_frame,
                                 orient="horizontal",
                                 command=tree.xview)

        tree.configure(yscrollcommand=scroll_y.set,
                       xscrollcommand=scroll_x.set)

        tree.pack(side="top", fill="both", expand=True)
        scroll_y.pack(side="right", fill="y")
        scroll_x.pack(side="bottom", fill="x")

        bottom = tk.Frame(self.root)
        bottom.pack(side="bottom", fill="x", pady=15)

        tk.Button(bottom, text="Cancel",
                  command=self.cancel_import).pack(side="right", padx=10)

        tk.Button(bottom, text="< Back",
                  command=self.create_step1).pack(side="right", padx=5)

        tk.Button(bottom, text="Finish",
                  command=self.finish_import).pack(side="right")

    # =====================================================
    # FINAL STEP
    # =====================================================

    def finish_import(self):
        self.dataframe = self.df
        messagebox.showinfo("Success", "Data Imported Successfully!")
        self.root.destroy()

    def cancel_import(self):
        self.dataframe = None
        self.root.destroy()

    # =====================================================

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()


# =========================================================
# LIBRARY FUNCTION
# =========================================================

def import_data():
    """
    Launch Importyx GUI and return imported pandas DataFrame.
    Returns None if user cancels.
    """
    root = tk.Tk()
    app = ImportyxApp(root)
    root.mainloop()
    return app.dataframe


# =========================================================
# DIRECT RUN SUPPORT
# =========================================================

if __name__ == "__main__":
    df = import_data()

    if df is not None:
        print("Imported Data:")
        print(df.head())
    else:
        print("Import cancelled.")