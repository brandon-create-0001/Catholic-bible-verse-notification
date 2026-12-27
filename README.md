# Catholic Random Verse

A lightweight, Steam-themed Windows desktop app that slides in a random Catholic scripture verse pop-up in the bottom-right corner of your screen with a customizable Windows chime. Preloaded with 100 Catholic Bible verses, an editor to add or paste your own, and built-in scheduling.

---

## Folder Contents
- `SteamVerseApp.py` — Main application (Verse Editor, Settings, and Floating Pop-Up)
- `create_shortcut.py` — One-click setup helper that creates the Desktop app icon automatically
- `verses.json` — Auto-generated file storing your saved verses, chime choice, timer, and schedule
- `README.md` — Setup and usage guide
- `TROUBLESHOOTING.txt` — Fixes for common setup or audio issues

---

## Part 1: First-Time Setup Guide

### Step 1: Install Python (If Not Already Installed)
1. Download **Python 3** from [python.org/downloads](https://python.org).
2. Run the installer and **check the box that says "Add python.exe to PATH"** at the bottom before clicking **Install Now**.
3. *(No extra `pip` packages or third-party libraries are required—everything uses Python's built-in modules).*

### Step 2: Set Up Your App Folder
1. Create a permanent folder anywhere on your PC (for example, `C:\Users\YourName\Documents\CatholicRandomVerse`).
2. Place **`SteamVerseApp.py`** and **`create_shortcut.py`** inside that folder.

### Step 3: Put the App Icon on Your Desktop
1. Double-click **`create_shortcut.py`** (or right-click inside your folder > **Open in Terminal** and run `py create_shortcut.py`).
2. A pop-up will confirm that **`Catholic Random Verse`** has been created on your Desktop, automatically linked to `pythonw.exe` so no black console window appears.
3. *(Optional)* Right-click the new Desktop shortcut > **Properties** > **Change Icon...** to choose any built-in Windows icon.

### Step 4: Launch & Verify
1. Double-click **`Catholic Random Verse`** on your Desktop.
2. On first launch, the app automatically creates **`verses.json`** in your folder with all 100 default Catholic verses.
3. Click **`▶ Test Pop-Up`** in the top-right corner to verify the floating card slides up and plays its chime.

---

## Part 2: How to Use the App

### 1. Set When the Pop-Up Auto-Opens (`⚙ Settings`)
All scheduling is controlled inside the app—no manual Windows Task Scheduler or Startup folder edits required:

1. Double-click **`Catholic Random Verse`** on your Desktop.
2. Click **`⚙ Settings`** in the top-right corner.
3. Under **When Should the Pop-Up Auto-Open?**, select one of the options:
   - **On Windows Startup / Sign-In (Event):** Pops up automatically whenever you boot up or log into Windows.
   - **At a Specific Time Every Day:** Enter any 24-hour time (e.g., `08:30` for 8:30 AM, or `20:00` for 8:00 PM) to trigger a daily pop-up at that exact time.
   - **Both (On Startup + At Daily Time):** Triggers both when you log in and at your scheduled daily time.
   - **Off (Manual Preview Only):** Turns off automatic pop-ups completely.
4. Choose your **Chime Sound** from the dropdown (selecting any sound plays a live preview; choose **Custom** if you drop your own `chime.wav` file into the app folder).
5. Set **Stay Visible (sec)** to choose how many seconds the pop-up stays on screen before sliding down (default: `60` seconds).
6. Click **Save & Apply Schedule**. *(The blue status line under the app title updates to confirm your active schedule).*

### 2. Add, Paste, Edit & Delete Verses
- **Add a New Verse:** Click **`+ New Blank Verse`** at the top-left of the sidebar, type or paste the scripture reference (e.g., `John 3:16`) and verse text, and click **Save Verse**.
- **Edit an Existing Verse:** Click any reference in the **Your Verses** list on the left, make your edits on the right, and click **Save Verse**.
- **Delete a Verse:** Select a verse in the list on the left and click **Delete Selected** in the bottom-right corner.

### 3. Preview or Dismiss a Pop-Up
- **Test Anytime:** Click **`▶ Test Pop-Up`** in the top-right corner. If you have a verse open in the editor, it previews that verse; if the editor is blank, it picks a random verse from your list.
- **Dismiss Early:** Click anywhere on the floating bottom-right pop-up card to slide it away immediately before the timer finishes.
