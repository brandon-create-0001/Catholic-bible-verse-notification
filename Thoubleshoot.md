========================================================================

CATHOLIC RANDOM VERSE — TROUBLESHOOTING GUIDE

========================================================================



1\. THE APP DOES NOT OPEN WHEN DOUBLE-CLICKED

&#x20;  - Cause: Windows doesn't know to open .py files with Python, or the

&#x20;    file accidentally has ".txt" hidden at the end (SteamVerseApp.py.txt).

&#x20;  - Fix A: In File Explorer, click View > Show > check "File name

&#x20;    extensions" and verify the file ends strictly in ".py".

&#x20;  - Fix B: Right-click SteamVerseApp.py > Open with > Choose another app >

&#x20;    select Python > click "Always".

&#x20;  - Fix C: For your Desktop shortcut, make sure the Target begins with

&#x20;    pythonw.exe followed by the full path in quotes:

&#x20;    pythonw.exe "C:\\Path\\To\\Your\\Folder\\SteamVerseApp.py"



2\. A BLACK COMMAND PROMPT WINDOW FLASHES OR STAYS OPEN

&#x20;  - Cause: The shortcut or command is using "python.exe" or "py.exe"

&#x20;    instead of "pythonw.exe" (windowless Python).

&#x20;  - Fix: Right-click your Desktop shortcut > Properties > change

&#x20;    "python.exe" or "py.exe" to "pythonw.exe" in the Target box.



3\. NO CHIME / SOUND PLAYS WHEN THE POP-UP APPEARS

&#x20;  - Fix A: Open the app > click "Settings" > select a different chime

&#x20;    from the Chime Sound dropdown to test which Windows audio files are

&#x20;    present on your PC.

&#x20;  - Fix B: Open Windows Volume Mixer (press Win + Ctrl + V, or right-click

&#x20;    the speaker icon in the taskbar > Open volume mixer) and check that

&#x20;    "Python" is not muted or turned down to 0.

&#x20;  - Fix C: If using "Custom (chime.wav in folder)", ensure your audio file

&#x20;    is a genuine 16-bit PCM .wav file (not an .mp3 renamed to .wav) and

&#x20;    is named exactly "chime.wav" inside the same folder as SteamVerseApp.py.



4\. POP-UP DOES NOT AUTO-OPEN ON WINDOWS STARTUP

&#x20;  - Fix A: Open the app > click "Settings" > select "On Windows Startup /

&#x20;    Sign-In" (or "Both") > click "Save \& Apply Schedule".

&#x20;  - Fix B: Check that the startup launcher file was created by pressing

&#x20;    Win + R, typing "shell:startup", and pressing Enter. You should see

&#x20;    "SteamVerseNotifierStartup.vbs" inside that folder.

&#x20;  - Fix C: If you moved SteamVerseApp.py to a different folder after

&#x20;    saving settings, open the app, click "Settings", and click "Save \&

&#x20;    Apply Schedule" again so Windows updates the file path.



5\. POP-UP DOES NOT AUTO-OPEN AT MY SCHEDULED DAILY TIME

&#x20;  - Fix A: Make sure your time in Settings uses 24-hour HH:MM format

&#x20;    (for example, 08:30 for 8:30 AM, or 20:00 for 8:00 PM).

&#x20;  - Fix B: Verify the task exists by pressing Win + R, typing

&#x20;    "taskschd.msc", pressing Enter, and looking for

&#x20;    "SteamVerseNotifierDaily" in the Task Scheduler Library.

&#x20;  - Fix C: Note that Windows Task Scheduler will not wake a sleeping PC

&#x20;    by default—if your PC was asleep at the scheduled time, it will wait

&#x20;    until the next day unless you enable "Run task as soon as possible

&#x20;    after a scheduled start is missed" in Task Scheduler > Properties >

&#x20;    Settings.



6\. TWO POP-UPS APPEAR AT THE SAME TIME ON STARTUP

&#x20;  - Cause: An older manual shortcut is still sitting in your Startup

&#x20;    folder alongside the automatic one created by Settings.

&#x20;  - Fix: Press Win + R, type "shell:startup", press Enter, and delete

&#x20;    any old shortcut you created earlier—keep only

&#x20;    "SteamVerseNotifierStartup.vbs".



7\. MY 100 DEFAULT VERSES AREN'T SHOWING UP

&#x20;  - Cause: An older "verses.json" file from an earlier test is still in

&#x20;    your folder, so the app loaded that instead of generating the 100

&#x20;    verses.

&#x20;  - Fix: Close the app, delete (or rename) "verses.json" in your app

&#x20;    folder, and reopen the app. It will automatically generate a fresh

&#x20;    "verses.json" containing all 100 Catholic verses.



8\. RESETTING THE APP COMPLETELY

&#x20;  - To reset all settings and verses back to factory defaults:

&#x20;    1. Open Settings > select "Off (Manual Preview Only)" > Save \& Apply

&#x20;       (this cleans up Windows Startup and Task Scheduler entries).

&#x20;    2. Delete "verses.json" from your app folder.

&#x20;    3. Reopen SteamVerseApp.py.

========================================================================



