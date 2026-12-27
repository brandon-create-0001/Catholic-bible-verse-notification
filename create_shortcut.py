import os
import subprocess
import sys
import tkinter as tk
from tkinter import messagebox

def main():
    app_dir = os.path.dirname(os.path.abspath(__file__))
    target_script = os.path.join(app_dir, "SteamVerseApp.py")

    if not os.path.exists(target_script):
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror(
            "File Not Found",
            f"Could not find SteamVerseApp.py in:\n{app_dir}\n\nMake sure create_shortcut.py is in the same folder.",
        )
        return

    # Find windowless pythonw.exe next to python.exe
    exe_dir = os.path.dirname(sys.executable)
    pythonw = os.path.join(exe_dir, "pythonw.exe")
    if not os.path.exists(pythonw):
        pythonw = sys.executable

    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    shortcut_path = os.path.join(desktop, "Catholic Random Verse.lnk")

    # Escape single quotes for PowerShell
    ps_shortcut = shortcut_path.replace("'", "''")
    ps_pythonw = pythonw.replace("'", "''")
    ps_script = target_script.replace("'", "''")
    ps_dir = app_dir.replace("'", "''")

    ps_cmd = (
        f"$ws = New-Object -ComObject WScript.Shell; "
        f"$sc = $ws.CreateShortcut('{ps_shortcut}'); "
        f"$sc.TargetPath = '{ps_pythonw}'; "
        f"$sc.Arguments = '\"{ps_script}\"'; "
        f"$sc.WorkingDirectory = '{ps_dir}'; "
        f"$sc.Description = 'Catholic Random Verse'; "
        f"$sc.Save()"
    )

    res = subprocess.run(
        ["powershell", "-NoProfile", "-Command", ps_cmd],
        capture_output=True,
        text=True,
        creationflags=0x08000000,
    )

    root = tk.Tk()
    root.withdraw()
    if res.returncode == 0:
        messagebox.showinfo(
            "Shortcut Created!",
            "A 'Catholic Random Verse' shortcut has been placed on your Desktop.",
        )
    else:
        messagebox.showerror("Error", f"Could not create shortcut:\n{res.stderr}")

if __name__ == "__main__":
    main()
