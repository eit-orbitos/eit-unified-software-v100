"""
EIT Unified Software V100.1 Windows Launcher
Safe local GUI launcher for running EIT test programs by double-click.
No Windows registry edits, no drivers, no services, no admin actions.
"""

import json
import subprocess
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
OUTPUTS = ROOT / "outputs"

SAFETY_STATUS = """
SAFE_SOFTWARE_ONLY: ACTIVE
SYMBOLIC_SOFTWARE_DOCUMENTATION_ONLY: ACTIVE
NO_WINDOWS_REGISTRY_EDIT: ACTIVE
NO_DRIVER_INSTALL: ACTIVE
NO_ADMIN_REQUIRED: ACTIVE
NO_HARDWARE_ACTION: ACTIVE
NO_FIRMWARE_ACTION: ACTIVE
NO_REAL_WORLD_CONTROL: ACTIVE
NO_OVERCLAIM: ACTIVE
FINAL_REDBOOK_LOCK: NOT_AUTHORIZED
"""

class EITLauncher(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("EIT Unified Software V100.1 Launcher")
        self.geometry("920x640")
        self.minsize(760, 520)

        self.selected_program = tk.StringVar(value=str(EXAMPLES / "test_program_001_home_path.eit"))

        self._build_ui()

    def _build_ui(self):
        title = tk.Label(
            self,
            text="EIT Unified Software V100.1 — Windows Launcher",
            font=("Segoe UI", 16, "bold"),
        )
        title.pack(pady=(12, 4))

        subtitle = tk.Label(
            self,
            text="Created by / Founder / Ideologist / Architect: Mr. Toni Mladenovski",
            font=("Segoe UI", 10),
        )
        subtitle.pack(pady=(0, 8))

        frame = tk.Frame(self)
        frame.pack(fill="x", padx=14, pady=8)

        tk.Label(frame, text="Selected .eit program:").pack(anchor="w")
        entry_row = tk.Frame(frame)
        entry_row.pack(fill="x", pady=4)

        self.entry = tk.Entry(entry_row, textvariable=self.selected_program)
        self.entry.pack(side="left", fill="x", expand=True)

        tk.Button(entry_row, text="Browse .eit", command=self.browse_program).pack(side="left", padx=6)

        button_row = tk.Frame(self)
        button_row.pack(fill="x", padx=14, pady=8)

        tk.Button(button_row, text="Run Selected Program", command=self.run_program, height=2).pack(side="left", padx=4)
        tk.Button(button_row, text="Run Built-in Tests", command=self.run_builtin_tests, height=2).pack(side="left", padx=4)
        tk.Button(button_row, text="Export 4096 Registry", command=self.export_registry, height=2).pack(side="left", padx=4)
        tk.Button(button_row, text="Open Outputs Folder", command=self.open_outputs, height=2).pack(side="left", padx=4)
        tk.Button(button_row, text="Safety Status", command=self.show_safety, height=2).pack(side="left", padx=4)

        self.output = scrolledtext.ScrolledText(self, wrap=tk.WORD, font=("Consolas", 10))
        self.output.pack(fill="both", expand=True, padx=14, pady=(8, 14))
        self.write("EIT Launcher ready.\n")
        self.write("Use Run Selected Program to execute .eit files safely.\n\n")

    def browse_program(self):
        path = filedialog.askopenfilename(
            initialdir=str(EXAMPLES),
            title="Choose EIT program",
            filetypes=[("EIT programs", "*.eit"), ("All files", "*.*")]
        )
        if path:
            self.selected_program.set(path)

    def _run_command(self, args):
        self.write("\\n> " + " ".join(args) + "\\n")
        try:
            proc = subprocess.run(
                args,
                cwd=str(ROOT),
                capture_output=True,
                text=True,
                timeout=30,
            )
            if proc.stdout:
                self.write(proc.stdout + "\\n")
            if proc.stderr:
                self.write(proc.stderr + "\\n")
            self.write(f"Return code: {proc.returncode}\\n")
            return proc.returncode
        except Exception as exc:
            self.write(f"ERROR: {exc}\\n")
            return 1

    def run_program(self):
        program = Path(self.selected_program.get())
        if not program.exists():
            messagebox.showerror("Missing program", f"Program not found:\\n{program}")
            return
        out_name = program.stem + "_launcher_output.json"
        out_path = OUTPUTS / out_name
        self._run_command([sys.executable, "-m", "eit_runtime.run", str(program), "--out", str(out_path)])
        self.write(f"Output target: {out_path}\\n")

    def run_builtin_tests(self):
        test_runner = ROOT / "scripts" / "run_builtin_tests.py"
        if test_runner.exists():
            self._run_command([sys.executable, str(test_runner)])
        else:
            # fallback for V100 package
            self._run_command([sys.executable, "-m", "eit_runtime.run", str(EXAMPLES / "test_program_001_home_path.eit")])
            self._run_command([sys.executable, "-m", "eit_runtime.run", str(EXAMPLES / "test_program_002_cross_cluster.eit")])

    def export_registry(self):
        self._run_command([sys.executable, "-m", "eit_runtime.export_registry"])

    def open_outputs(self):
        OUTPUTS.mkdir(exist_ok=True)
        try:
            if sys.platform.startswith("win"):
                subprocess.Popen(["explorer", str(OUTPUTS)])
            elif sys.platform == "darwin":
                subprocess.Popen(["open", str(OUTPUTS)])
            else:
                subprocess.Popen(["xdg-open", str(OUTPUTS)])
        except Exception as exc:
            self.write(f"Could not open outputs folder: {exc}\\n")

    def show_safety(self):
        messagebox.showinfo("EIT V100.1 Safety Status", SAFETY_STATUS.strip())

    def write(self, text):
        self.output.insert(tk.END, text)
        self.output.see(tk.END)

def main():
    app = EITLauncher()
    app.mainloop()

if __name__ == "__main__":
    main()
