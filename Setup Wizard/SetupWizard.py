import os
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

# ==============================================================================
# EMBEDDED MAIN APPLICATION CODE (SteamVerseApp.py)
# ==============================================================================
MAIN_APP_CODE = r'''import datetime
import json
import os
import random
import subprocess
import sys
import tkinter as tk
from tkinter import messagebox

try:
    import winsound
except ImportError:
    winsound = None

# --- PATHS & CONFIG ---
APP_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPT_PATH = os.path.abspath(__file__)
DATA_FILE = os.path.join(APP_DIR, "verses.json")
CUSTOM_CHIME = os.path.join(APP_DIR, "chime.wav")
WIN_MEDIA = r"C:\Windows\Media"
TASK_NAME = "SteamVerseNotifierDaily"
STARTUP_DIR = os.path.join(
    os.environ.get("APPDATA", ""),
    r"Microsoft\Windows\Start Menu\Programs\Startup",
)
STARTUP_VBS = os.path.join(STARTUP_DIR, "SteamVerseNotifierStartup.vbs")

# Steam Color Palette
BG_DARK = "#171a21"
BG_PANEL = "#1b2838"
BG_INPUT = "#2a475e"
ACCENT_BLUE = "#66c0f4"
ACCENT_GREEN = "#5c7e10"
ACCENT_GREEN_HOVER = "#75a114"
TEXT_WHITE = "#ffffff"
TEXT_MUTED = "#c7d5e0"
BORDER_COLOR = "#2a475e"

CHIME_OPTIONS = {
    "Soft Message (Steam-like)": os.path.join(WIN_MEDIA, "Windows Notify Messaging.wav"),
    "Gentle Bell (Calendar)": os.path.join(WIN_MEDIA, "Windows Notify Calendar.wav"),
    "Three-Note Chime (Email)": os.path.join(WIN_MEDIA, "Windows Notify Email.wav"),
    "System Ding (Generic)": os.path.join(WIN_MEDIA, "Windows Notify System Generic.wav"),
    "Clean Upward (Unlock)": os.path.join(WIN_MEDIA, "Windows Unlock.wav"),
    "Classic Chimes": os.path.join(WIN_MEDIA, "chimes.wav"),
    "Custom (chime.wav in folder)": CUSTOM_CHIME,
    "Mute (No Sound)": "",
}

DEFAULT_VERSES = [
    {"ref": "Genesis 1:1", "text": "In the beginning God created the heavens and the earth."},
    {"ref": "Genesis 1:27", "text": "So God created man in his own image, in the image of God he created him; male and female he created them."},
    {"ref": "Exodus 14:14", "text": "The Lord will fight for you, and you have only to be still."},
    {"ref": "Deuteronomy 31:6", "text": "Be strong and of good courage, do not fear or be in dread of them: for it is the Lord your God who goes with you; he will not fail you or forsake you."},
    {"ref": "Joshua 1:9", "text": "Be strong and of good courage; be not frightened, neither be dismayed, for the Lord your God is with you wherever you go."},
    {"ref": "Joshua 24:15", "text": "As for me and my house, we will serve the Lord."},
    {"ref": "1 Samuel 16:7", "text": "For the Lord sees not as man sees; man looks on the outward appearance, but the Lord looks on the heart."},
    {"ref": "Tobit 4:15", "text": "And what you hate, do not do to any one."},
    {"ref": "Tobit 12:8", "text": "Prayer is good when accompanied by fasting, almsgiving, and righteousness."},
    {"ref": "Judith 16:13", "text": "I will sing to my God a new song: O Lord, you are great and glorious, wonderful in strength, invincible."},
    {"ref": "1 Chronicles 16:11", "text": "Seek the Lord and his strength, seek his presence continually!"},
    {"ref": "2 Chronicles 7:14", "text": "If my people who are called by my name humble themselves, and pray and seek my face, and turn from their wicked ways, then I will hear from heaven."},
    {"ref": "Psalm 1:1-2", "text": "Blessed is the man who walks not in the counsel of the wicked, but his delight is in the law of the Lord."},
    {"ref": "Psalm 16:8", "text": "I keep the Lord always before me; because he is at my right hand, I shall not be moved."},
    {"ref": "Psalm 18:2", "text": "The Lord is my rock, and my fortress, and my deliverer, my God, my rock, in whom I take refuge."},
    {"ref": "Psalm 23:1", "text": "The Lord is my shepherd, I shall not want."},
    {"ref": "Psalm 23:4", "text": "Even though I walk through the valley of the shadow of death, I fear no evil; for you are with me; your rod and your staff, they comfort me."},
    {"ref": "Psalm 27:1", "text": "The Lord is my light and my salvation; whom shall I fear? The Lord is the stronghold of my life; of whom shall I be afraid?"},
    {"ref": "Psalm 34:8", "text": "O taste and see that the Lord is good! Happy is the man who takes refuge in him!"},
    {"ref": "Psalm 34:18", "text": "The Lord is near to the brokenhearted, and saves the crushed in spirit."},
    {"ref": "Psalm 37:4", "text": "Take delight in the Lord, and he will give you the desires of your heart."},
    {"ref": "Psalm 46:1", "text": "God is our refuge and strength, a very present help in trouble."},
    {"ref": "Psalm 46:10", "text": "Be still, and know that I am God. I am exalted among the nations, I am exalted in the earth!"},
    {"ref": "Psalm 51:10", "text": "Create in me a clean heart, O God, and put a new and right spirit within me."},
    {"ref": "Psalm 55:22", "text": "Cast your burden on the Lord, and he will sustain you; he will never permit the righteous to be moved."},
    {"ref": "Psalm 91:1-2", "text": "He who dwells in the shelter of the Most High, who abides in the shadow of the Almighty, will say to the Lord, 'My refuge and my fortress; my God, in whom I trust.'"},
    {"ref": "Psalm 103:2-3", "text": "Bless the Lord, O my soul, and forget not all his benefits, who forgives all your iniquity, who heals all your diseases."},
    {"ref": "Psalm 118:24", "text": "This is the day which the Lord has made; let us rejoice and be glad in it."},
    {"ref": "Psalm 119:105", "text": "Your word is a lamp to my feet and a light to my path."},
    {"ref": "Psalm 121:1-2", "text": "I lift up my eyes to the hills. From whence does my help come? My help comes from the Lord, who made heaven and earth."},
    {"ref": "Psalm 139:14", "text": "I praise you, for you are fearful and wonderful. Wonderful are your works!"},
    {"ref": "Proverbs 3:5-6", "text": "Trust in the Lord with all your heart, and do not rely on your own insight. In all your ways acknowledge him, and he will make straight your paths."},
    {"ref": "Proverbs 4:23", "text": "Keep your heart with all vigilance; for from it flow the springs of life."},
    {"ref": "Proverbs 16:3", "text": "Commit your work to the Lord, and your plans will be established."},
    {"ref": "Proverbs 18:10", "text": "The name of the Lord is a strong tower; the righteous man runs into it and is safe."},
    {"ref": "Ecclesiastes 3:1", "text": "For everything there is a season, and a time for every matter under heaven."},
    {"ref": "Wisdom 3:1", "text": "But the souls of the righteous are in the hand of God, and no torment will ever touch them."},
    {"ref": "Wisdom 7:26", "text": "For she is a reflection of eternal light, a spotless mirror of the working of God, and an image of his goodness."},
    {"ref": "Sirach 2:1", "text": "My son, if you come forward to serve the Lord, prepare yourself for temptation."},
    {"ref": "Sirach 2:10", "text": "Consider the ancient generations and see: who ever trusted in the Lord and was put to shame?"},
    {"ref": "Sirach 6:14", "text": "A faithful friend is a sturdy shelter: he that has found one has found a treasure."},
    {"ref": "Isaiah 26:3", "text": "You keep him in perfect peace, whose mind is stayed on you, because he trusts in you."},
    {"ref": "Isaiah 40:31", "text": "They who wait for the Lord shall renew their strength, they shall mount up with wings like eagles, they shall run and not be weary."},
    {"ref": "Isaiah 41:10", "text": "Fear not, for I am with you, be not dismayed, for I am your God; I will strengthen you, I will help you."},
    {"ref": "Isaiah 43:1", "text": "Fear not, for I have redeemed you; I have called you by name, you are mine."},
    {"ref": "Jeremiah 29:11", "text": "For I know the plans I have for you, says the Lord, plans for welfare and not for evil, to give you a future and a hope."},
    {"ref": "Lamentations 3:22-23", "text": "The steadfast love of the Lord never ceases, his mercies never come to an end; they are new every morning."},
    {"ref": "Micah 6:8", "text": "He has showed you, O man, what is good; and what does the Lord require of you but to do justice, and to love kindness, and to walk humbly with your God?"},
    {"ref": "Zephaniah 3:17", "text": "The Lord, your God, is in your midst, a warrior who gives victory; he will rejoice over you with gladness."},
    {"ref": "Matthew 5:3", "text": "Blessed are the poor in spirit, for theirs is the kingdom of heaven."},
    {"ref": "Matthew 5:8", "text": "Blessed are the pure in heart, for they shall see God."},
    {"ref": "Matthew 5:9", "text": "Blessed are the peacemakers, for they shall be called sons of God."},
    {"ref": "Matthew 5:14", "text": "You are the light of the world. A city set on a hill cannot be hid."},
    {"ref": "Matthew 6:33", "text": "Seek first his kingdom and his righteousness, and all these things shall be yours as well."},
    {"ref": "Matthew 7:7", "text": "Ask, and it will be given you; seek, and you will find; knock, and it will be opened to you."},
    {"ref": "Matthew 11:28", "text": "Come to me, all who labor and are heavy laden, and I will give you rest."},
    {"ref": "Matthew 16:18", "text": "And I tell you, you are Peter, and on this rock I will build my Church, and the powers of death shall not prevail against it."},
    {"ref": "Matthew 19:26", "text": "With men this is impossible, but with God all things are possible."},
    {"ref": "Matthew 22:37", "text": "You shall love the Lord your God with all your heart, and with all your soul, and with all your mind."},
    {"ref": "Matthew 28:20", "text": "Lo, I am with you always, to the close of the age."},
    {"ref": "Mark 9:23", "text": "All things are possible to him who believes."},
    {"ref": "Mark 10:27", "text": "With men it is impossible, but not with God; for all things are possible with God."},
    {"ref": "Luke 1:28", "text": "Hail, full of grace, the Lord is with you!"},
    {"ref": "Luke 1:37", "text": "For with God nothing will be impossible."},
    {"ref": "Luke 1:38", "text": "And Mary said, 'Behold, I am the handmaid of the Lord; let it be to me according to your word.'"},
    {"ref": "Luke 6:31", "text": "And as you wish that men would do to you, do so to them."},
    {"ref": "Luke 11:9", "text": "And I tell you, Ask, and it will be given you; seek, and you will find; knock, and it will be opened to you."},
    {"ref": "John 1:5", "text": "The light shines in the darkness, and the darkness has not overcome it."},
    {"ref": "John 3:16", "text": "For God so loved the world that he gave his only Son, that whoever believes in him should not perish but have eternal life."},
    {"ref": "John 6:35", "text": "Jesus said to them, 'I am the bread of life; he who comes to me shall not hunger, and he who believes in me shall never thirst.'"},
    {"ref": "John 8:12", "text": "I am the light of the world; he who follows me will not walk in darkness, but will have the light of life."},
    {"ref": "John 10:10", "text": "I came that they may have life, and have it abundantly."},
    {"ref": "John 13:34", "text": "A new commandment I give to you, that you love one another; even as I have loved you, that you also love one another."},
    {"ref": "John 14:6", "text": "Jesus said to him, 'I am the way, and the truth, and the life; no one comes to the Father, but by me.'"},
    {"ref": "John 14:27", "text": "Peace I leave with you; my peace I give to you; not as the world gives do I give to you. Let not your hearts be troubled, neither let them be afraid."},
    {"ref": "John 15:5", "text": "I am the vine, you are the branches. He who abides in me, and I in him, he it is that bears much fruit, for apart from me you can do nothing."},
    {"ref": "John 16:33", "text": "In the world you have tribulation; but be of good cheer, I have overcome the world."},
    {"ref": "Acts 1:8", "text": "But you shall receive power when the Holy Spirit has come upon you; and you shall be my witnesses."},
    {"ref": "Romans 5:8", "text": "But God shows his love for us in that while we were yet sinners Christ died for us."},
    {"ref": "Romans 8:28", "text": "We know that in everything God works for good with those who love him, who are called according to his purpose."},
    {"ref": "Romans 8:31", "text": "If God is for us, who is against us?"},
    {"ref": "Romans 8:38-39", "text": "Neither death, nor life, nor angels, nor principalities, nor things present, nor things to come, will be able to separate us from the love of God in Christ Jesus our Lord."},
    {"ref": "Romans 12:12", "text": "Rejoice in your hope, be patient in tribulation, be constant in prayer."},
    {"ref": "Romans 15:13", "text": "May the God of hope fill you with all joy and peace in believing, so that by the power of the Holy Spirit you may abound in hope."},
    {"ref": "1 Corinthians 10:13", "text": "God is faithful, and he will not let you be tempted beyond your strength."},
    {"ref": "1 Corinthians 13:4-5", "text": "Love is patient and kind; love is not jealous or boastful; it is not arrogant or rude."},
    {"ref": "1 Corinthians 13:13", "text": "So faith, hope, love abide, these three; but the greatest of these is love."},
    {"ref": "1 Corinthians 16:13-14", "text": "Be watchful, stand firm in your faith, be courageous, be strong. Let all that you do be done in love."},
    {"ref": "2 Corinthians 5:7", "text": "For we walk by faith, not by sight."},
    {"ref": "2 Corinthians 12:9", "text": "My grace is sufficient for you, for my power is made perfect in weakness."},
    {"ref": "Galatians 5:22-23", "text": "The fruit of the Spirit is love, joy, peace, patience, kindness, goodness, faithfulness, gentleness, self-control."},
    {"ref": "Ephesians 2:8", "text": "For by grace you have been saved through faith; and this is not your own doing, it is the gift of God."},
    {"ref": "Ephesians 6:10-11", "text": "Finally, be strong in the Lord and in the strength of his might. Put on the whole armor of God."},
    {"ref": "Philippians 4:6-7", "text": "Have no anxiety about anything, but in everything by prayer and supplication with thanksgiving let your requests be made known to God."},
    {"ref": "Philippians 4:8", "text": "Whatever is true, whatever is honorable, whatever is just, whatever is pure, whatever is lovely, think about these things."},
    {"ref": "Philippians 4:13", "text": "I can do all things in him who strengthens me."},
    {"ref": "Colossians 3:23", "text": "Whatever your task, work heartily, as serving the Lord and not men."},
    {"ref": "1 Thessalonians 5:16-18", "text": "Rejoice always, pray constantly, give thanks in all circumstances; for this is the will of God in Christ Jesus for you."},
    {"ref": "2 Timothy 1:7", "text": "For God did not give us a spirit of timidity but a spirit of power and love and self-control."},
    {"ref": "Hebrews 11:1", "text": "Now faith is the assurance of things hoped for, the conviction of things not seen."},
    {"ref": "Hebrews 13:8", "text": "Jesus Christ is the same yesterday and today and for ever."},
    {"ref": "James 1:5", "text": "If any of you lacks wisdom, let him ask God, who gives to all men generously and without reproaching, and it will be given him."},
    {"ref": "1 Peter 5:7", "text": "Cast all your anxieties on him, for he cares about you."},
    {"ref": "1 John 4:18", "text": "There is no fear in love, but perfect love casts out fear."},
    {"ref": "Revelation 21:4", "text": "He will wipe away every tear from their eyes, and death shall be no more, neither shall there be mourning nor crying nor pain any more."}
]

DEFAULT_DATA = {
    "display_seconds": 60,
    "chime_name": "Soft Message (Steam-like)",
    "trigger_mode": "startup",
    "trigger_time": "09:00",
    "verses": DEFAULT_VERSES,
}

def get_pythonw_path():
    exe_dir = os.path.dirname(sys.executable)
    pw = os.path.join(exe_dir, "pythonw.exe")
    return pw if os.path.exists(pw) else sys.executable

def apply_schedule_settings(mode: str, daily_time: str):
    pythonw = get_pythonw_path()
    if mode in ("startup", "both"):
        vbs_content = (
            'Set WshShell = CreateObject("WScript.Shell")\n'
            f'WshShell.Run """{pythonw}"" ""{SCRIPT_PATH}"" --startup", 0, False\n'
        )
        os.makedirs(STARTUP_DIR, exist_ok=True)
        with open(STARTUP_VBS, "w", encoding="utf-8") as f:
            f.write(vbs_content)
    else:
        if os.path.exists(STARTUP_VBS):
            try:
                os.remove(STARTUP_VBS)
            except OSError:
                pass

    if mode in ("time", "both"):
        try:
            datetime.datetime.strptime(daily_time, "%H:%M")
        except ValueError:
            raise ValueError("Time must be in 24-hour HH:MM format (e.g., 08:30 or 19:15).")

        task_cmd = f'"{pythonw}" "{SCRIPT_PATH}" --startup'
        cmd = [
            "schtasks", "/Create", "/F",
            "/TN", TASK_NAME,
            "/TR", task_cmd,
            "/SC", "DAILY",
            "/ST", daily_time,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, creationflags=0x08000000)
        if res.returncode != 0:
            raise RuntimeError(res.stderr.strip() or "Could not create scheduled time task.")
    else:
        subprocess.run(
            ["schtasks", "/Delete", "/F", "/TN", TASK_NAME],
            capture_output=True, text=True, creationflags=0x08000000,
        )

def play_chime(chime_name: str):
    if not winsound or chime_name == "Mute (No Sound)":
        return
    path = CHIME_OPTIONS.get(chime_name, CHIME_OPTIONS["Soft Message (Steam-like)"])
    if path and os.path.exists(path):
        try:
            winsound.PlaySound(path, winsound.SND_FILENAME | winsound.SND_ASYNC)
        except Exception:
            pass

def load_data():
    if not os.path.exists(DATA_FILE):
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA.copy()
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            for k, v in DEFAULT_DATA.items():
                if k not in data:
                    data[k] = v
            return data
    except Exception:
        return DEFAULT_DATA.copy()

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

class SteamToastWindow:
    def __init__(self, parent, reference: str, verse: str, duration: int, chime_name: str, on_close=None):
        self.win = tk.Toplevel(parent)
        self.win.overrideredirect(True)
        self.win.attributes("-topmost", True)
        self.win.configure(bg=BORDER_COLOR)
        self.duration = max(3, duration)
        self.on_close = on_close

        self.width = 370
        self.height = 125

        screen_w = self.win.winfo_screenwidth()
        screen_h = self.win.winfo_screenheight()
        self.target_x = screen_w - self.width - 16
        self.target_y = screen_h - self.height - 56
        self.current_y = screen_h + 10

        self.win.geometry(f"{self.width}x{self.height}+{self.target_x}+{self.current_y}")

        card = tk.Frame(self.win, bg=BG_DARK, padx=14, pady=12)
        card.place(x=1, y=1, width=self.width - 2, height=self.height - 2)

        accent = tk.Frame(card, bg=ACCENT_BLUE, width=3)
        accent.pack(side="left", fill="y", padx=(0, 12))

        content = tk.Frame(card, bg=BG_DARK)
        content.pack(side="left", fill="both", expand=True)

        header = tk.Label(
            content,
            text=f"CATHOLIC RANDOM VERSE  •  {reference.upper()}",
            font=("Segoe UI", 8, "bold"),
            fg=ACCENT_BLUE,
            bg=BG_DARK,
            anchor="w",
        )
        header.pack(fill="x", pady=(0, 4))

        body = tk.Label(
            content,
            text=f"“{verse}”",
            font=("Segoe UI", 10),
            fg=TEXT_MUTED,
            bg=BG_DARK,
            wraplength=self.width - 54,
            justify="left",
            anchor="nw",
        )
        body.pack(fill="both", expand=True)

        for widget in (self.win, card, accent, content, header, body):
            widget.bind("<Button-1>", lambda e: self.slide_out())

        play_chime(chime_name)
        self.slide_in()

    def slide_in(self):
        if not self.win.winfo_exists():
            return
        if self.current_y > self.target_y:
            self.current_y = max(self.target_y, self.current_y - 8)
            self.win.geometry(f"{self.width}x{self.height}+{self.target_x}+{self.current_y}")
            self.win.after(10, self.slide_in)
        else:
            self.win.after(self.duration * 1000, self.slide_out)

    def slide_out(self):
        if not self.win.winfo_exists():
            return
        screen_h = self.win.winfo_screenheight()
        if self.current_y < screen_h + 10:
            self.current_y += 8
            self.win.geometry(f"{self.width}x{self.height}+{self.target_x}+{self.current_y}")
            self.win.after(10, self.slide_out)
        else:
            self.win.destroy()
            if self.on_close:
                self.on_close()

class SettingsModal:
    def __init__(self, parent_app):
        self.app = parent_app
        self.data = parent_app.data

        self.win = tk.Toplevel(parent_app.root)
        self.win.title("Catholic Random Verse — Settings")
        self.win.geometry("450x460")
        self.win.resizable(False, False)
        self.win.configure(bg=BG_DARK)
        self.win.transient(parent_app.root)
        self.win.grab_set()

        parent_app.root.update_idletasks()
        px = parent_app.root.winfo_x() + (parent_app.root.winfo_width() // 2) - 225
        py = parent_app.root.winfo_y() + (parent_app.root.winfo_height() // 2) - 230
        self.win.geometry(f"+{px}+{py}")

        self._build_ui()

    def _build_ui(self):
        header = tk.Frame(self.win, bg=BG_DARK, padx=22, pady=14)
        header.pack(fill="x")
        tk.Label(
            header,
            text="⚙ NOTIFICATION SETTINGS",
            font=("Segoe UI", 12, "bold"),
            fg=TEXT_WHITE,
            bg=BG_DARK,
        ).pack(side="left")

        body = tk.Frame(self.win, bg=BG_PANEL, padx=22, pady=18)
        body.pack(fill="both", expand=True)

        tk.Label(
            body,
            text="WHEN SHOULD THE POP-UP AUTO-OPEN?",
            font=("Segoe UI", 9, "bold"),
            fg=ACCENT_BLUE,
            bg=BG_PANEL,
            anchor="w",
        ).pack(fill="x", pady=(0, 8))

        self.mode_var = tk.StringVar(value=self.data.get("trigger_mode", "startup"))

        modes = [
            ("startup", "On Windows Startup / Sign-In (Event)"),
            ("time", "At a Specific Time Every Day"),
            ("both", "Both (On Startup + At Daily Time)"),
            ("manual", "Off (Manual Preview Only)"),
        ]

        for val, label in modes:
            rb = tk.Radiobutton(
                body,
                text=label,
                variable=self.mode_var,
                value=val,
                font=("Segoe UI", 10),
                fg=TEXT_WHITE,
                bg=BG_PANEL,
                selectcolor=BG_DARK,
                activebackground=BG_PANEL,
                activeforeground=ACCENT_BLUE,
                anchor="w",
                cursor="hand2",
                command=self._toggle_time_state,
            )
            rb.pack(fill="x", pady=2)

        time_row = tk.Frame(body, bg=BG_PANEL)
        time_row.pack(fill="x", pady=(8, 16), padx=(22, 0))

        tk.Label(
            time_row,
            text="Daily Time (24h HH:MM):",
            font=("Segoe UI", 9),
            fg=TEXT_MUTED,
            bg=BG_PANEL,
        ).pack(side="left", padx=(0, 8))

        self.time_var = tk.StringVar(value=self.data.get("trigger_time", "09:00"))
        self.time_entry = tk.Entry(
            time_row,
            textvariable=self.time_var,
            width=8,
            font=("Segoe UI", 10, "bold"),
            bg=BG_DARK,
            fg=TEXT_WHITE,
            disabledbackground="#121820",
            disabledforeground="#556677",
            insertbackground=TEXT_WHITE,
            relief="flat",
            justify="center",
        )
        self.time_entry.pack(side="left", ipady=4)

        tk.Label(
            time_row,
            text="e.g. 08:30 or 20:00",
            font=("Segoe UI", 8),
            fg="#8f98a0",
            bg=BG_PANEL,
        ).pack(side="left", padx=(8, 0))

        tk.Label(
            body,
            text="CHIME & DISPLAY DURATION",
            font=("Segoe UI", 9, "bold"),
            fg=ACCENT_BLUE,
            bg=BG_PANEL,
            anchor="w",
        ).pack(fill="x", pady=(4, 8))

        chime_row = tk.Frame(body, bg=BG_PANEL)
        chime_row.pack(fill="x", pady=(0, 10))

        tk.Label(
            chime_row,
            text="Chime Sound:",
            font=("Segoe UI", 9),
            fg=TEXT_MUTED,
            bg=BG_PANEL,
            width=14,
            anchor="w",
        ).pack(side="left")

        saved_chime = self.data.get("chime_name", "Soft Message (Steam-like)")
        if saved_chime not in CHIME_OPTIONS:
            saved_chime = "Soft Message (Steam-like)"

        self.chime_var = tk.StringVar(value=saved_chime)
        chime_menu = tk.OptionMenu(
            chime_row,
            self.chime_var,
            *CHIME_OPTIONS.keys(),
            command=lambda name: play_chime(name),
        )
        chime_menu.config(
            font=("Segoe UI", 9),
            bg=BG_DARK,
            fg=TEXT_WHITE,
            activebackground=BG_INPUT,
            activeforeground=ACCENT_BLUE,
            relief="flat",
            highlightthickness=0,
            bd=0,
            padx=8,
            pady=4,
            cursor="hand2",
        )
        chime_menu["menu"].config(
            bg=BG_DARK,
            fg=TEXT_WHITE,
            activebackground=BG_INPUT,
            activeforeground=ACCENT_BLUE,
            font=("Segoe UI", 9),
        )
        chime_menu.pack(side="left", fill="x", expand=True)

        dur_row = tk.Frame(body, bg=BG_PANEL)
        dur_row.pack(fill="x", pady=(0, 16))

        tk.Label(
            dur_row,
            text="Stay Visible (sec):",
            font=("Segoe UI", 9),
            fg=TEXT_MUTED,
            bg=BG_PANEL,
            width=14,
            anchor="w",
        ).pack(side="left")

        self.dur_var = tk.StringVar(value=str(self.data.get("display_seconds", 60)))
        tk.Entry(
            dur_row,
            textvariable=self.dur_var,
            width=8,
            font=("Segoe UI", 10),
            bg=BG_DARK,
            fg=TEXT_WHITE,
            insertbackground=TEXT_WHITE,
            relief="flat",
            justify="center",
        ).pack(side="left", ipady=4)

        footer = tk.Frame(self.win, bg=BG_DARK, padx=22, pady=12)
        footer.pack(fill="x")

        tk.Button(
            footer,
            text="Save & Apply Schedule",
            font=("Segoe UI", 9, "bold"),
            bg=ACCENT_GREEN,
            fg=TEXT_WHITE,
            activebackground=ACCENT_GREEN_HOVER,
            activeforeground=TEXT_WHITE,
            relief="flat",
            padx=14,
            pady=6,
            cursor="hand2",
            command=self.save_settings,
        ).pack(side="right")

        tk.Button(
            footer,
            text="Cancel",
            font=("Segoe UI", 9),
            bg=BG_INPUT,
            fg=TEXT_MUTED,
            activebackground="#3a5e7d",
            activeforeground=TEXT_WHITE,
            relief="flat",
            padx=12,
            pady=6,
            cursor="hand2",
            command=self.win.destroy,
        ).pack(side="right", padx=(0, 10))

        self._toggle_time_state()

    def _toggle_time_state(self):
        mode = self.mode_var.get()
        self.time_entry.config(state="normal" if mode in ("time", "both") else "disabled")

    def save_settings(self):
        mode = self.mode_var.get()
        daily_time = self.time_var.get().strip()
        chime = self.chime_var.get()

        try:
            sec = int(self.dur_var.get().strip())
            if sec < 3:
                sec = 3
        except ValueError:
            sec = 60

        try:
            apply_schedule_settings(mode, daily_time)
        except Exception as e:
            messagebox.showerror("Schedule Error", str(e), parent=self.win)
            return

        self.data["trigger_mode"] = mode
        self.data["trigger_time"] = daily_time
        self.data["chime_name"] = chime
        self.data["display_seconds"] = sec
        save_data(self.data)
        self.app.update_status_badge()
        self.win.destroy()
        messagebox.showinfo("Settings Saved", "Your pop-up schedule and settings have been updated!")

class VerseManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Catholic Random Verse")
        self.root.geometry("760x540")
        self.root.minsize(680, 480)
        self.root.configure(bg=BG_DARK)

        self.data = load_data()
        self.selected_index = None

        self._build_ui()
        self._refresh_list()
        self.update_status_badge()

    def _build_ui(self):
        header = tk.Frame(self.root, bg=BG_DARK, pady=14, padx=20)
        header.pack(fill="x")

        title_box = tk.Frame(header, bg=BG_DARK)
        title_box.pack(side="left")

        tk.Label(
            title_box,
            text="CATHOLIC RANDOM VERSE",
            font=("Segoe UI", 14, "bold"),
            fg=TEXT_WHITE,
            bg=BG_DARK,
            anchor="w",
        ).pack(fill="x")

        self.status_lbl = tk.Label(
            title_box,
            text="",
            font=("Segoe UI", 8, "bold"),
            fg=ACCENT_BLUE,
            bg=BG_DARK,
            anchor="w",
        )
        self.status_lbl.pack(fill="x")

        controls = tk.Frame(header, bg=BG_DARK)
        controls.pack(side="right")

        settings_btn = tk.Button(
            controls,
            text="⚙ Settings",
            font=("Segoe UI", 9, "bold"),
            bg=BG_INPUT,
            fg=TEXT_WHITE,
            activebackground=ACCENT_BLUE,
            activeforeground=BG_DARK,
            relief="flat",
            padx=12,
            pady=5,
            cursor="hand2",
            command=lambda: SettingsModal(self),
        )
        settings_btn.pack(side="left", padx=(0, 10))

        preview_btn = tk.Button(
            controls,
            text="▶ Test Pop-Up",
            font=("Segoe UI", 9, "bold"),
            bg=ACCENT_GREEN,
            fg=TEXT_WHITE,
            activebackground=ACCENT_GREEN_HOVER,
            activeforeground=TEXT_WHITE,
            relief="flat",
            padx=12,
            pady=5,
            cursor="hand2",
            command=self.preview_popup,
        )
        preview_btn.pack(side="left")

        main = tk.Frame(self.root, bg=BG_PANEL, padx=20, pady=18)
        main.pack(fill="both", expand=True)

        left_col = tk.Frame(main, bg=BG_PANEL, width=235)
        left_col.pack(side="left", fill="y", padx=(0, 18))
        left_col.pack_propagate(False)

        new_btn = tk.Button(
            left_col,
            text="+ New Blank Verse",
            font=("Segoe UI", 9, "bold"),
            bg=ACCENT_BLUE,
            fg=BG_DARK,
            activebackground="#8cd2f7",
            activeforeground=BG_DARK,
            relief="flat",
            pady=6,
            cursor="hand2",
            command=self.clear_editor,
        )
        new_btn.pack(fill="x", pady=(0, 12))

        self.count_lbl = tk.Label(
            left_col,
            text="YOUR VERSES",
            font=("Segoe UI", 9, "bold"),
            fg=ACCENT_BLUE,
            bg=BG_PANEL,
            anchor="w",
        )
        self.count_lbl.pack(fill="x", pady=(0, 6))

        list_frame = tk.Frame(left_col, bg=BG_DARK, bd=1, relief="flat")
        list_frame.pack(fill="both", expand=True)

        scrollbar = tk.Scrollbar(list_frame, orient="vertical")
        self.listbox = tk.Listbox(
            list_frame,
            bg=BG_DARK,
            fg=TEXT_MUTED,
            selectbackground=BG_INPUT,
            selectforeground=TEXT_WHITE,
            font=("Segoe UI", 10),
            borderwidth=0,
            highlightthickness=0,
            activestyle="none",
            yscrollcommand=scrollbar.set,
        )
        scrollbar.config(command=self.listbox.yview)
        scrollbar.pack(side="right", fill="y")
        self.listbox.pack(side="left", fill="both", expand=True, padx=6, pady=6)
        self.listbox.bind("<<ListboxSelect>>", self.on_select)

        right_col = tk.Frame(main, bg=BG_PANEL)
        right_col.pack(side="left", fill="both", expand=True)

        tk.Label(
            right_col,
            text="SCRIPTURE REFERENCE (e.g. John 3:16)",
            font=("Segoe UI", 9, "bold"),
            fg=ACCENT_BLUE,
            bg=BG_PANEL,
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        self.ref_entry = tk.Entry(
            right_col,
            font=("Segoe UI", 11),
            bg=BG_DARK,
            fg=TEXT_WHITE,
            insertbackground=TEXT_WHITE,
            relief="flat",
        )
        self.ref_entry.pack(fill="x", ipady=6, pady=(0, 14))

        tk.Label(
            right_col,
            text="VERSE TEXT (Paste or type below)",
            font=("Segoe UI", 9, "bold"),
            fg=ACCENT_BLUE,
            bg=BG_PANEL,
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        self.text_box = tk.Text(
            right_col,
            font=("Segoe UI", 11),
            bg=BG_DARK,
            fg=TEXT_WHITE,
            insertbackground=TEXT_WHITE,
            relief="flat",
            wrap="word",
            padx=10,
            pady=10,
        )
        self.text_box.pack(fill="both", expand=True, pady=(0, 14))

        btn_row = tk.Frame(right_col, bg=BG_PANEL)
        btn_row.pack(fill="x")

        save_btn = tk.Button(
            btn_row,
            text="Save Verse",
            font=("Segoe UI", 10, "bold"),
            bg=ACCENT_BLUE,
            fg=BG_DARK,
            activebackground="#8cd2f7",
            relief="flat",
            padx=18,
            pady=6,
            cursor="hand2",
            command=self.save_verse,
        )
        save_btn.pack(side="left")

        del_btn = tk.Button(
            btn_row,
            text="Delete Selected",
            font=("Segoe UI", 9),
            bg="#3b2327",
            fg="#ff8a8a",
            activebackground="#593238",
            activeforeground=TEXT_WHITE,
            relief="flat",
            padx=12,
            pady=6,
            cursor="hand2",
            command=self.delete_verse,
        )
        del_btn.pack(side="right")

    def update_status_badge(self):
        mode = self.data.get("trigger_mode", "startup")
        t = self.data.get("trigger_time", "09:00")
        labels = {
            "startup": "AUTO-OPEN: ON WINDOWS STARTUP",
            "time": f"AUTO-OPEN: DAILY AT {t}",
            "both": f"AUTO-OPEN: STARTUP + DAILY AT {t}",
            "manual": "AUTO-OPEN: OFF (MANUAL ONLY)",
        }
        self.status_lbl.config(text=labels.get(mode, ""))

    def _refresh_list(self):
        self.listbox.delete(0, tk.END)
        for v in self.data["verses"]:
            self.listbox.insert(tk.END, f"  {v['ref']}")
        self.count_lbl.config(text=f"YOUR VERSES ({len(self.data['verses'])})")

    def on_select(self, event):
        sel = self.listbox.curselection()
        if not sel:
            return
        self.selected_index = sel[0]
        verse = self.data["verses"][self.selected_index]
        self.ref_entry.delete(0, tk.END)
        self.ref_entry.insert(0, verse["ref"])
        self.text_box.delete("1.0", tk.END)
        self.text_box.insert("1.0", verse["text"])

    def clear_editor(self):
        self.selected_index = None
        self.listbox.selection_clear(0, tk.END)
        self.ref_entry.delete(0, tk.END)
        self.text_box.delete("1.0", tk.END)
        self.ref_entry.focus()

    def save_verse(self):
        ref = self.ref_entry.get().strip()
        text = self.text_box.get("1.0", tk.END).strip()
        if not ref or not text:
            messagebox.showwarning("Missing Info", "Please enter both a reference and the verse text.")
            return

        entry = {"ref": ref, "text": text}
        if self.selected_index is not None:
            self.data["verses"][self.selected_index] = entry
        else:
            self.data["verses"].append(entry)
            self.selected_index = len(self.data["verses"]) - 1

        save_data(self.data)
        self._refresh_list()
        self.listbox.selection_set(self.selected_index)

    def delete_verse(self):
        if self.selected_index is None:
            return
        del self.data["verses"][self.selected_index]
        save_data(self.data)
        self.clear_editor()
        self._refresh_list()

    def preview_popup(self):
        ref = self.ref_entry.get().strip()
        text = self.text_box.get("1.0", tk.END).strip()

        if not ref or not text:
            if not self.data["verses"]:
                messagebox.showinfo("No Verses", "Add at least one verse first!")
                return
            choice = random.choice(self.data["verses"])
            ref, text = choice["ref"], choice["text"]

        SteamToastWindow(
            self.root,
            ref,
            text,
            self.data.get("display_seconds", 60),
            chime_name=self.data.get("chime_name", "Soft Message (Steam-like)"),
        )

def run_startup_popup():
    data = load_data()
    verses = data.get("verses", [])
    if not verses:
        return
    choice = random.choice(verses)
    root = tk.Tk()
    root.withdraw()
    SteamToastWindow(
        root,
        choice["ref"],
        choice["text"],
        data.get("display_seconds", 60),
        chime_name=data.get("chime_name", "Soft Message (Steam-like)"),
        on_close=root.destroy,
    )
    root.mainloop()

if __name__ == "__main__":
    if "--startup" in sys.argv:
        run_startup_popup()
    else:
        app_root = tk.Tk()
        VerseManagerApp(app_root)
        app_root.mainloop()
'''

README_TEXT = """# Catholic Random Verse

A lightweight, Steam-themed Windows desktop app that slides in a random Catholic scripture verse pop-up in the bottom-right corner of your screen with a customizable Windows chime. Preloaded with 100 Catholic Bible verses, an editor to add or paste your own, and built-in scheduling.

## How to Use
1. Double-click **Catholic Random Verse** on your Desktop to open the editor.
2. Click **⚙ Settings** in the top-right corner to choose when the pop-up auto-opens (Windows Startup, a specific daily time, or both), pick your chime sound, and adjust how long the card stays on screen.
3. Click **+ New Blank Verse** to add your own verses, or select any existing verse on the left to edit or delete it.
4. Click **▶ Test Pop-Up** anytime to preview the card and chime.
"""

TROUBLESHOOT_TEXT = """========================================================================
CATHOLIC RANDOM VERSE — TROUBLESHOOTING GUIDE
========================================================================
1. NO SOUND PLAYS:
   - Open Settings > pick another Chime Sound from the dropdown.
   - Check Windows Volume Mixer (Win + Ctrl + V) and make sure Python is
     not muted.

2. POP-UP DOES NOT OPEN ON STARTUP OR SCHEDULED TIME:
   - Open Settings > select your schedule > click "Save & Apply Schedule".
   - If you moved the app folder, re-run SetupWizard.py to update paths.
========================================================================
"""

class SetupWizardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Catholic Random Verse — Setup Wizard")
        self.root.geometry("540x430")
        self.root.resizable(False, False)
        self.root.configure(bg=BG_DARK)

        default_dir = os.path.join(os.path.expanduser("~"), "Documents", "CatholicRandomVerse")
        self.dir_var = tk.StringVar(value=default_dir)
        self.desktop_var = tk.BooleanVar(value=True)
        self.startup_var = tk.BooleanVar(value=True)
        self.installed_script = None

        self._build_ui()

    def _build_ui(self):
        # Top Header
        header = tk.Frame(self.root, bg=BG_DARK, padx=24, pady=18)
        header.pack(fill="x")

        tk.Label(
            header,
            text="CATHOLIC RANDOM VERSE",
            font=("Segoe UI", 15, "bold"),
            fg=TEXT_WHITE,
            bg=BG_DARK,
            anchor="w",
        ).pack(fill="x")

        tk.Label(
            header,
            text="Installation & Setup Wizard",
            font=("Segoe UI", 9, "bold"),
            fg=ACCENT_BLUE,
            bg=BG_DARK,
            anchor="w",
        ).pack(fill="x")

        # Main Panel
        self.body = tk.Frame(self.root, bg=BG_PANEL, padx=24, pady=20)
        self.body.pack(fill="both", expand=True)

        tk.Label(
            self.body,
            text="1. CHOOSE INSTALLATION FOLDER",
            font=("Segoe UI", 9, "bold"),
            fg=ACCENT_BLUE,
            bg=BG_PANEL,
            anchor="w",
        ).pack(fill="x", pady=(0, 6))

        dir_row = tk.Frame(self.body, bg=BG_PANEL)
        dir_row.pack(fill="x", pady=(0, 18))

        tk.Entry(
            dir_row,
            textvariable=self.dir_var,
            font=("Segoe UI", 10),
            bg=BG_DARK,
            fg=TEXT_WHITE,
            insertbackground=TEXT_WHITE,
            relief="flat",
        ).pack(side="left", fill="x", expand=True, ipady=6, padx=(0, 8))

        tk.Button(
            dir_row,
            text="Browse...",
            font=("Segoe UI", 9, "bold"),
            bg=BG_INPUT,
            fg=TEXT_WHITE,
            activebackground=ACCENT_BLUE,
            activeforeground=BG_DARK,
            relief="flat",
            padx=12,
            pady=5,
            cursor="hand2",
            command=self.browse_dir,
        ).pack(side="right")

        tk.Label(
            self.body,
            text="2. SETUP OPTIONS",
            font=("Segoe UI", 9, "bold"),
            fg=ACCENT_BLUE,
            bg=BG_PANEL,
            anchor="w",
        ).pack(fill="x", pady=(0, 8))

        tk.Checkbutton(
            self.body,
            text="Create 'Catholic Random Verse' shortcut on my Desktop",
            variable=self.desktop_var,
            font=("Segoe UI", 10),
            fg=TEXT_WHITE,
            bg=BG_PANEL,
            selectcolor=BG_DARK,
            activebackground=BG_PANEL,
            activeforeground=ACCENT_BLUE,
            anchor="w",
            cursor="hand2",
        ).pack(fill="x", pady=3)

        tk.Checkbutton(
            self.body,
            text="Enable automatic verse pop-up when Windows starts",
            variable=self.startup_var,
            font=("Segoe UI", 10),
            fg=TEXT_WHITE,
            bg=BG_PANEL,
            selectcolor=BG_DARK,
            activebackground=BG_PANEL,
            activeforeground=ACCENT_BLUE,
            anchor="w",
            cursor="hand2",
        ).pack(fill="x", pady=3)

        self.status_box = tk.Label(
            self.body,
            text="Ready to install 100 Catholic verses, the editor app, and documentation.",
            font=("Segoe UI", 9),
            fg=TEXT_MUTED,
            bg=BG_PANEL,
            anchor="w",
            wraplength=480,
            justify="left",
        )
        self.status_box.pack(fill="x", pady=(18, 0))

        # Bottom Footer
        self.footer = tk.Frame(self.root, bg=BG_DARK, padx=24, pady=14)
        self.footer.pack(fill="x")

        self.install_btn = tk.Button(
            self.footer,
            text="Install Now",
            font=("Segoe UI", 10, "bold"),
            bg=ACCENT_GREEN,
            fg=TEXT_WHITE,
            activebackground=ACCENT_GREEN_HOVER,
            activeforeground=TEXT_WHITE,
            relief="flat",
            padx=18,
            pady=6,
            cursor="hand2",
            command=self.run_install,
        )
        self.install_btn.pack(side="right")

        tk.Button(
            self.footer,
            text="Close",
            font=("Segoe UI", 9),
            bg=BG_INPUT,
            fg=TEXT_MUTED,
            activebackground="#3a5e7d",
            activeforeground=TEXT_WHITE,
            relief="flat",
            padx=14,
            pady=6,
            cursor="hand2",
            command=self.root.destroy,
        ).pack(side="right", padx=(0, 10))

    def browse_dir(self):
        chosen = filedialog.askdirectory(initialdir=self.dir_var.get())
        if chosen:
            self.dir_var.set(os.path.normpath(chosen))

    def get_pythonw(self):
        exe_dir = os.path.dirname(sys.executable)
        pw = os.path.join(exe_dir, "pythonw.exe")
        return pw if os.path.exists(pw) else sys.executable

    def run_install(self):
        install_dir = self.dir_var.get().strip()
        if not install_dir:
            messagebox.showwarning("Invalid Folder", "Please choose a valid installation folder.")
            return

        try:
            os.makedirs(install_dir, exist_ok=True)

            script_path = os.path.join(install_dir, "SteamVerseApp.py")
            readme_path = os.path.join(install_dir, "README.md")
            trouble_path = os.path.join(install_dir, "TROUBLESHOOTING.txt")

            with open(script_path, "w", encoding="utf-8") as f:
                f.write(MAIN_APP_CODE)
            with open(readme_path, "w", encoding="utf-8") as f:
                f.write(README_TEXT)
            with open(trouble_path, "w", encoding="utf-8") as f:
                f.write(TROUBLESHOOT_TEXT)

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
            else:
                if os.path.exists(vbs_path):
                    os.remove(vbs_path)

            self.installed_script = script_path
            self.status_box.config(
                text=f"✔ Installation complete!\nInstalled to: {install_dir}",
                fg="#8bc53f",
            )
            self.install_btn.config(
                text="▶ Launch App Now",
                command=self.launch_installed_app,
            )

        except Exception as e:
            messagebox.showerror("Installation Error", f"Something went wrong:\n{e}")

    def launch_installed_app(self):
        if self.installed_script and os.path.exists(self.installed_script):
            pythonw = self.get_pythonw()
            subprocess.Popen(
                [pythonw, self.installed_script],
                cwd=os.path.dirname(self.installed_script),
            )
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    SetupWizardApp(root)
    root.mainloop()
