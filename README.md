# Catholic Random Verse

A lightweight, Steam-themed Windows desktop app that slides in a random Catholic scripture verse pop-up in the bottom-right corner of your screen with a customizable Windows chime. Comes preloaded with 100 Catholic Bible verses, an editor to add or paste your own, and built-in scheduling.

---

## Setup Guide (3 Easy Steps)

### Step 1: Make Sure Python Is Installed
1. Download **Python 3** from [python.org/downloads](https://python.org) (if not already installed).
2. Run the installer and **check the box that says "Add python.exe to PATH"** at the bottom before clicking **Install Now**.

### Step 2: Download & Extract the Files
1. Click the green **`<> Code`** button at the top of this GitHub page > **Download ZIP**.
2. Right-click the downloaded ZIP file > **Extract All...** > click **Extract** so all files (`SetupWizard.py`, `SteamVerseApp.py`, `README.md`, and `TROUBLESHOOTING.txt`) are together in one folder.

### Step 3: Run the Setup Wizard
1. Open the extracted folder.
2. Double-click **`SetupWizard.py`** *(or right-click an empty space inside the folder > **Open in Terminal**, type `py SetupWizard.py`, and press **Enter**)*.
3. Choose where you want the app installed (default: `Documents\CatholicRandomVerse`) and click **Install Now**.
   - The wizard automatically copies the app files into your chosen folder, places a **`Catholic Random Verse`** icon on your Desktop, and sets up auto-startup when Windows boots.
4. Click **Launch App Now** (or double-click **`Catholic Random Verse`** on your Desktop anytime).

---

## How to Use the App

### Set Auto-Open Schedule & Chime (`⚙ Settings`)
1. Double-click **`Catholic Random Verse`** on your Desktop.
2. Click **`⚙ Settings`** in the top-right corner.
3. Choose when the pop-up should appear automatically:
   - **On Windows Startup / Sign-In:** Pops up automatically every time you turn on or log into Windows.
   - **At a Specific Time Every Day:** Enter any 24-hour time (e.g., `08:30` for 8:30 AM, or `20:00` for 8:00 PM).
   - **Both:** Triggers both on Windows startup and at your scheduled daily time.
   - **Off (Manual Preview Only):** Disables automatic pop-ups.
4. Pick a **Chime Sound** and set **Stay Visible (sec)** (default: `60` seconds).
5. Click **Save & Apply Schedule**.

### Add, Edit & Test Verses
- **Add a Verse:** Click **`+ New Blank Verse`** at the top-left, paste your scripture reference and verse text, and click **Save Verse**.
- **Edit or Delete:** Click any verse in the list on the left to edit or delete it.
- **Test Anytime:** Click **`▶ Test Pop-Up`** in the top-right corner to preview the card and chime immediately. *(Click anywhere on the floating card to dismiss it early).*

---

## Manual Setup (If Skipping the Wizard)
If you prefer not to use `SetupWizard.py`:
1. Move **`SteamVerseApp.py`**, **`README.md`**, and **`TROUBLESHOOTING.txt`** into a permanent folder on your PC.
2. Right-click an empty space inside that folder > **Open in Terminal** > run `py SteamVerseApp.py`.
3. To create a Desktop icon manually, right-click **`SteamVerseApp.py`** > **Show more options** > **Create shortcut**, and drag that shortcut onto your Desktop.
