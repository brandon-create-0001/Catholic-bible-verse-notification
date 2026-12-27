import os
import shutil
import subprocess
import sys
import tkinter as tk
from tkinter import filedialog, messagebox

# Steam Color Palette
BG_DARK = "#171a21"
BG_PANEL = "#1b2838"
BG_INPUT = "#2a475e"
ACCENT_BLUE = "#66c0f4"
ACCENT_GREEN = "#5c7e10"
ACCENT_GREEN_HOVER = "#75a114"
TEXT_WHITE = "#ffffff"
TEXT_MUTED = "#c7d5e0"

class SetupWizardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Catholic Random Verse — Setup Wizard")
        self.root.geometry("540x430")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_DARK)

        self.source_dir = os.path.dirname(os.path.abspath(__file__))
        default_dir = os.path.join(os.path.expanduser("~"), "Documents", "CatholicRandomVerse")
        self.dir_var = tk.StringVar(value=default_dir)
        self.desktop_var = tk.BooleanVar(value=True)
        self.startup_var = tk.BooleanVar(value=True)
        self.installed_script = None

        self._build_ui()

    def _build_ui(self):
        header = tk.Frame(self.root, bg=BG_DARK, padx=24, pady=18)
        header.pack(fill="x")

        tk.Label(
            header, text="CATHOLIC RANDOM VERSE",
            font=("Segoe UI", 15, "bold"), fg=TEXT_WHITE, bg=BG_DARK, anchor="w",
        ).pack(fill="x")

        tk.Label(
            header, text="Installation & Setup Wizard",
            font=("Segoe UI", 9, "bold"), fg=ACCENT_BLUE, bg=BG_DARK, anchor="w",
        ).pack(fill="x")

        body = tk.Frame(self.root, bg=BG_PANEL, padx=24, pady=20)
        body.pack(fill="both", expand=True)

        tk.Label(
            body, text="1. CHOOSE INSTALLATION FOLDER",
            font=("Segoe UI", 9, "bold"), fg=ACCENT_BLUE, bg=BG_PANEL, anchor="w",
        ).pack(fill="x", pady=(0, 6))

        dir_row = tk.Frame(body, bg=BG_PANEL)
        dir_row.pack(fill="x", pady=(0, 18))

        tk.Entry(
            dir_row, textvariable=self.dir_var, font=("Segoe UI", 10),
            bg=BG_DARK, fg=TEXT_WHITE, insertbackground=TEXT_WHITE, relief="flat",
        ).pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))

        tk.Button(
            dir_row, text="Browse...", font=("Segoe UI", 9, "bold"),
            bg=BG_INPUT, fg=TEXT_WHITE, activebackground=ACCENT_BLUE,
            activeforeground=BG_DARK, relief="flat", padx=12, pady=5,
            cursor="hand2", command=self.browse_dir,
        ).pack(side="right")

        tk.Label(
            body, text="2. SETUP OPTIONS",
            font=("Segoe UI", 9, "bold"), fg=ACCENT_BLUE, bg=BG_PANEL, anchor="w",
        ).pack(fill="x", pady=(0, 8))

        tk.Checkbutton(
            body, text="Create 'Catholic Random Verse' shortcut on my Desktop",
            variable=self.desktop_var, font=("Segoe UI", 10), fg=TEXT_WHITE,
            bg=BG_PANEL, selectcolor=BG_DARK, activebackground=BG_PANEL,
            activeforeground=ACCENT_BLUE, anchor="w", cursor="hand2",
        ).pack(fill="x", pady=3)

        tk.Checkbutton(
            body, text="Enable automatic verse pop-up when Windows starts",
            variable=self.startup_var, font=("Segoe UI", 10), fg=TEXT_WHITE,
            bg=BG_PANEL, selectcolor=BG_DARK, activebackground=BG_PANEL,
            activeforeground=ACCENT_BLUE, anchor="w", cursor="hand2",
        ).pack(fill="x", pady=3)

        self.status_box = tk.Label(
            body, text="Ready to install Catholic Random Verse and configure your shortcuts.",
            font=("Segoe UI", 9), fg=TEXT_MUTED, bg=BG_PANEL,
            anchor="w", wraplength=480, justify="left",
        )
        self.status_box.pack(fill="x", pady=(18, 0))

        footer = tk.Frame(self.root, bg=BG_DARK, padx=24, pady=14)
        footer.pack(fill="x")

        self.install_btn = tk.Button(
            footer, text="Install Now", font=("Segoe UI", 10, "bold"),
            bg=ACCENT_GREEN, fg=TEXT_WHITE, activebackground=ACCENT_GREEN_HOVER,
            activeforeground=TEXT_WHITE, relief="flat", padx=18, pady=6,
            cursor="hand2", command=self.run_install,
        )
        self.install_btn.pack(side="right")

        tk.Button(
            footer, text="Close", font=("Segoe UI", 9),
            bg=BG_INPUT, fg=TEXT_MUTED, activebackground="#3a5e7d",
            activeforeground=TEXT_WHITE, relief="flat", padx=14, pady=6,
            cursor="hand2", command=self.root.destroy,
        ).pack(side="right", padx=(0, 10))

    def browse_dir(self):
        chosen = filedialog.askdirectory(initialdir=self.dir_var.get())
        if chosen:
            self.dir_var.set(os.path.normpath(chosen))

    def get_pythonw(self):
        exe_dir = os.path.dirname(sys.executable)
        pw = os.path.join(exe_dir, "pythonw.exe")
        if os.path.exists(pw):
            return pw
        pyw = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "pyw.exe")
        return pyw if os.path.exists(pyw) else sys.executable

    def run_install(self):
        install_dir = self.dir_var.get().strip()
        if not install_dir:
            messagebox.showwarning("Invalid Folder", "Please choose a valid installation folder.")
            return

        src_app = os.path.join(self.source_dir, "SteamVerseApp.py")
        if not os.path.exists(src_app):
            messagebox.showerror(
                "Missing File",
                "Could not find SteamVerseApp.py in the same folder as SetupWizard.py.\n"
                "Make sure you extracted the full ZIP folder first.",
            )
            return

        try:
            os.makedirs(install_dir, exist_ok=True)
            for fname in ("SteamVerseApp.py", "README.md", "TROUBLESHOOTING.txt"):
                src = os.path.join(self.source_dir, fname)
                dst = os.path.join(install_dir, fname)
                if os.path.exists(src) and os.path.abspath(src) != os.path.abspath(dst):
                    shutil.copy2(src, dst)

            script_path = os.path.join(install_dir, "SteamVerseApp.py")
            pythonw = self.get_pythonw()

            # 1. Create Desktop Shortcut
            if self.desktop_var.get():
                desktop = os.path.join(os.path.expanduser("~"), "Desktop")
                sc_path = os.path.join(desktop, "Catholic Random Verse.lnk").replace("'", "''")
                ps_pw = pythonw.replace("'", "''")
                ps_sp = script_path.replace("'", "''")
                ps_dir = install_dir.replace("'", "''")

                ps_cmd = (
                    f"$ws = New-Object -ComObject WScript.Shell; "
                    f"$sc = $ws.CreateShortcut('{sc_path}'); "
                    f"$sc.TargetPath = '{ps_pw}'; "
                    f"$sc.Arguments = '\"{ps_sp}\"'; "
                    f"$sc.WorkingDirectory = '{ps_dir}'; "
                    f"$sc.Description = 'Catholic Random Verse'; "
                    f"$sc.Save()"
                )
                subprocess.run(
                    ["powershell", "-NoProfile", "-Command", ps_cmd],
                    capture_output=True, text=True, creationflags=0x08000000,
                )

            # 2. Configure Windows Startup Event
            startup_dir = os.path.join(
                os.environ.get("APPDATA", ""),
                r"Microsoft\Windows\Start Menu\Programs\Startup",
            )
            vbs_path = os.path.join(startup_dir, "SteamVerseNotifierStartup.vbs")
            if self.startup_var.get():
                os.makedirs(startup_dir, exist_ok=True)
                vbs_code = (
                    'Set WshShell = CreateObject("WScript.Shell")\n'
                    f'WshShell.Run """{pythonw}"" ""{script_path}"" --startup", 0, False\n'
                )
                with open(vbs_path, "w", encoding="utf-8") as f:
                    f.write(vbs_code)
            elif os.path.exists(vbs_path):
                os.remove(vbs_path)

            self.installed_script = script_path
            self.status_box.config(
                text=f"Installation complete! Installed to:\n{install_dir}",
                fg="#8bc53f",
            )
            self.install_btn.config(text="Launch App Now", command=self.launch_installed_app)

        except Exception as e:
            messagebox.showerror("Installation Error", f"Something went wrong:\n{e}")

    def launch_installed_app(self):
        if not self.installed_script or not os.path.exists(self.installed_script):
            messagebox.showerror("Error", "Could not find SteamVerseApp.py to launch.")
            return
        try:
            subprocess.Popen(
                [self.get_pythonw(), self.installed_script],
                cwd=os.path.dirname(self.installed_script),
                creationflags=0x00000008,
                close_fds=True,
            )
            self.root.after(400, self.root.destroy)
        except Exception as e:
            messagebox.showerror("Launch Error", f"Could not open the app:\n{e}")

if __name__ == "__main__":
    root = tk.Tk()
    SetupWizardApp(root)
    root.mainloop()
