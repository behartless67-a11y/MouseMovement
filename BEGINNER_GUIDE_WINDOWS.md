# Complete Beginner's Guide - Windows

This guide assumes you know nothing about Python or command line tools. We'll walk through everything step-by-step with screenshots descriptions.

## What This Tool Does

This script will automatically click on your Microsoft Teams window every 2-15 minutes (at random times) to keep it active. This prevents Teams from showing you as "Away" or "Inactive".

## Step 1: Install Python (If You Don't Have It)

### 1.1 Check if Python is Already Installed

1. Press the **Windows key** on your keyboard (the key with the Windows logo)
2. Type `cmd` and press **Enter**
3. A black window will open (this is called Command Prompt)
4. Type exactly this: `python --version` and press **Enter**

**If you see something like "Python 3.12.0"** - Great! Python is installed. Skip to Step 2.

**If you see an error or "not recognized"** - You need to install Python. Continue below.

### 1.2 Download Python

1. Open your web browser (Chrome, Edge, Firefox, etc.)
2. Go to: https://www.python.org/downloads/
3. You'll see a big yellow button that says **"Download Python 3.x.x"**
4. Click that button
5. Wait for the file to download (it's about 25-30 MB)

### 1.3 Install Python

1. Find the downloaded file (usually in your Downloads folder)
2. It will be named something like `python-3.12.0-amd64.exe`
3. **Double-click** the file to run it
4. **IMPORTANT:** On the first screen, you'll see a checkbox that says **"Add Python to PATH"**
   - **CHECK THIS BOX!** This is very important.
5. Click **"Install Now"**
6. Wait for installation to complete (takes 2-5 minutes)
7. Click **"Close"** when done

### 1.4 Verify Python Installation

1. Press **Windows key**
2. Type `cmd` and press **Enter**
3. Type `python --version` and press **Enter**
4. You should now see something like "Python 3.12.0"

**If it still doesn't work:**
- Restart your computer and try again
- The PATH setting needs a restart to take effect

## Step 2: Extract the Files

1. Find the **teams-keep-active.zip** file you received
2. **Right-click** on it
3. Choose **"Extract All..."**
4. Click **"Extract"**
5. A new folder will open with all the files inside
6. **Remember where this folder is!** You'll need it later.
   - Example location: `C:\Users\YourName\Downloads\teams-keep-active`

## Step 3: Install Required Libraries

### 3.1 Open Command Prompt in the Right Folder

**Method 1 (Easy way):**
1. Open the folder where you extracted the files
2. Click on the **address bar** at the top (where it shows the folder path)
3. Type `cmd` and press **Enter**
4. A Command Prompt window will open, already in the right folder!

**Method 2 (Manual way):**
1. Press **Windows key**
2. Type `cmd` and press **Enter**
3. Type `cd ` (that's cd followed by a space)
4. Drag the folder from File Explorer into the Command Prompt window
5. Press **Enter**

### 3.2 Install the Libraries

In the Command Prompt window that's now open, type this command exactly:

```
pip install -r requirements.txt
```

Press **Enter** and wait. You'll see text scrolling by - that's normal. It will say things like:
- "Collecting pyautogui..."
- "Installing collected packages..."
- "Successfully installed..."

This takes about 30 seconds to 1 minute.

**If you see an error about "pip not found":**
- Try `python -m pip install -r requirements.txt` instead

## Step 4: Run the Script

### 4.1 Make Sure Teams is Running

1. Open Microsoft Teams
2. Log in if you haven't already
3. Leave Teams open - don't close it

### 4.2 Start the Script

In the same Command Prompt window (from Step 3), type:

```
python keep_teams_active.py
```

Press **Enter**

### 4.3 What You'll See

The window will show something like:

```
Starting Teams Keep-Active Script...
Press Ctrl+C to stop
[10:30:45] Teams window activated
Waiting 8 minutes and 23 seconds until next activation...
```

**This means it's working!**

The script will:
- Find your Teams window
- Bring it to the front
- Wait a random amount of time (between 2 and 15 minutes)
- Repeat forever until you stop it

### 4.4 Minimize the Window

1. You can **minimize** the Command Prompt window (click the **-** button in the top right)
2. Don't close it! Minimized is fine.
3. The script keeps running in the background
4. You can check on it anytime by clicking on it in your taskbar

## Step 5: Stopping the Script

When you want to stop the script (at the end of your workday):

1. Click on the Command Prompt window to bring it up
2. Press **Ctrl+C** on your keyboard (hold Ctrl, then press C)
3. You'll see "Stopping script..."
4. Close the Command Prompt window

## Running It Again Later

You don't need to reinstall anything! Next time:

1. Open Microsoft Teams
2. Open Command Prompt in the script folder (Step 3.1)
3. Type `python keep_teams_active.py` and press Enter
4. Done!

## Troubleshooting

### "Teams window not found"

**Problem:** The script can't find Teams.

**Solutions:**
- Make sure Microsoft Teams is actually running
- Make sure the Teams window is not minimized to the system tray
- Click on Teams once to make sure it's active, then start the script again

### "python is not recognized..."

**Problem:** Python isn't installed correctly or not in PATH.

**Solutions:**
- Go back to Step 1.3 and reinstall Python
- **Make sure to check "Add Python to PATH"**
- Restart your computer after installation

### "No module named 'pyautogui'"

**Problem:** The required libraries aren't installed.

**Solutions:**
- Go back to Step 3 and run the `pip install` command
- Make sure you're in the correct folder when you run the command

### Script Stops Working

**Problem:** The script closed or stopped for some reason.

**Solutions:**
- Just run it again: `python keep_teams_active.py`
- Check that Teams is still running
- Make sure your computer didn't go to sleep

### Computer Goes to Sleep

**Problem:** Your computer sleep settings might interfere.

**Solutions:**
- Go to Windows Settings > System > Power & Sleep
- Set "When plugged in, PC goes to sleep after" to a longer time or "Never"
- This prevents your computer from sleeping during work

## Tips for Using This Tool

1. **Start it at the beginning of your workday**
   - Open Teams first, then run the script

2. **Keep the Command Prompt minimized**
   - It's fine to minimize it, just don't close it

3. **You can still use your computer normally**
   - The script only briefly activates Teams
   - You can work on other things

4. **Remember to stop it at the end of the day**
   - Press Ctrl+C in the Command Prompt

5. **If Teams crashes or you restart it**
   - Stop the script (Ctrl+C)
   - Restart Teams
   - Start the script again

## Understanding the Output

When the script runs, you'll see messages like:

```
[14:23:11] Teams window activated
Waiting 12 minutes and 47 seconds until next activation...
```

- `[14:23:11]` - The time when it activated Teams
- `Waiting 12 minutes and 47 seconds` - How long until it does it again
- Each time will be different (between 2 and 15 minutes)

## Why Random Timing?

The script uses random intervals (2-15 minutes) to make it look natural:
- Sometimes it's quick (2-3 minutes)
- Sometimes it's longer (10-15 minutes)
- This unpredictable pattern looks like real human behavior
- It's less likely to appear as automated activity

## Need More Help?

If you're still stuck:
1. Make sure you followed each step exactly
2. Restart your computer and try again
3. Make sure Teams is installed and working normally
4. Check that you extracted all the files from the ZIP
5. Try running Command Prompt "as Administrator" (right-click cmd, choose "Run as administrator")

Remember: This tool is meant to help during legitimate work hours when you're actually at your desk and available!
