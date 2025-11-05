# Complete Beginner's Guide - Mac

This guide assumes you know nothing about Python or Terminal. We'll walk through everything step-by-step.

## What This Tool Does

This script will automatically bring your Microsoft Teams window to the front every 2-15 minutes (at random times) to keep it active. This prevents Teams from showing you as "Away" or "Inactive".

## Step 1: Check Python Installation

Good news! Your Mac probably already has Python installed.

### 1.1 Open Terminal

1. Click the **magnifying glass** icon in the top-right corner (Spotlight Search)
   - Or press **Command (⌘) + Space**
2. Type `terminal` and press **Return**
3. A window with white or black background will open - this is Terminal

### 1.2 Check Python Version

In the Terminal window, type:

```bash
python3 --version
```

Press **Return**

You should see something like: `Python 3.9.6` or similar

**If you see an error:**
1. Go to https://www.python.org/downloads/
2. Download the latest Python for macOS
3. Run the installer
4. Come back and try the command again

## Step 2: Extract the Files

1. Find the **teams-keep-active.zip** file you received
2. **Double-click** it to extract
3. A folder named **teams-keep-active** will appear
4. **Remember where this folder is!**
   - It's probably in your Downloads folder
   - Example: `/Users/YourName/Downloads/teams-keep-active`

## Step 3: Grant Accessibility Permissions

**This is the most important step for Mac users!**

The script needs permission to control your computer. Without this, it won't work.

### 3.1 Open System Preferences/Settings

**On macOS Ventura (13) or later:**
1. Click the **Apple menu**  in the top-left corner
2. Choose **System Settings**
3. Click **Privacy & Security** in the sidebar
4. Scroll down and click **Accessibility**

**On older macOS versions:**
1. Click the **Apple menu**  in the top-left corner
2. Choose **System Preferences**
3. Click **Security & Privacy**
4. Click the **Privacy** tab
5. Select **Accessibility** from the list on the left

### 3.2 Add Terminal to Accessibility

1. Click the **lock icon** at the bottom (or top) to make changes
2. Enter your Mac password
3. Look for **Terminal** in the list
   - If it's there, make sure the checkbox is **checked**
   - If it's NOT there, click the **+** button
4. Navigate to **Applications** > **Utilities**
5. Select **Terminal** and click **Open**
6. Make sure the checkbox next to Terminal is **checked**

**Important:** You may need to do this step AFTER running the script once. If the script doesn't work, come back here and check again.

## Step 4: Navigate to the Script Folder

### 4.1 Find Your Folder Path

1. Open **Finder**
2. Find the **teams-keep-active** folder you extracted
3. **Right-click** (or Control-click) on the folder
4. Hold the **Option (⌥)** key
5. You'll see **"Copy 'teams-keep-active' as Pathname"** - click it
6. The full path is now copied!

### 4.2 Go to the Folder in Terminal

In your Terminal window, type:

```bash
cd
```

(That's `cd` followed by a **space**)

Then press **Command (⌘) + V** to paste the path you copied

Press **Return**

**Alternative Easy Method:**
1. Type `cd ` (with a space after cd)
2. Drag the folder from Finder directly into the Terminal window
3. Press **Return**

You're now "inside" the folder in Terminal!

## Step 5: Run the Script

### 5.1 Make Sure Teams is Running

1. Open **Microsoft Teams**
2. Log in if you haven't already
3. Leave Teams open - don't quit it

### 5.2 Start the Script

In Terminal (make sure you're still in the script folder), type:

```bash
python3 keep_teams_active_mac.py
```

Press **Return**

### 5.3 What You'll See

The Terminal will show something like:

```
Starting Teams Keep-Active Script for Mac...
Press Ctrl+C to stop

Note: You may need to grant accessibility permissions to Terminal/iTerm
Go to System Preferences > Security & Privacy > Privacy > Accessibility

[10:30:45] Teams window activated
Waiting 8 minutes and 23 seconds until next activation...
```

**This means it's working!**

### 5.4 If You See "Could not activate Teams window"

This means the accessibility permissions aren't set correctly:

1. Go back to Step 3
2. Make sure Terminal is in the Accessibility list
3. Make sure it's **checked**
4. You may need to:
   - Uncheck it and check it again
   - Remove Terminal and add it again
   - Restart Terminal and try again

## Step 6: Keep It Running

### 6.1 Minimize Terminal (Don't Close It!)

1. Click the **yellow button** in the top-left of Terminal
2. This minimizes it to the Dock
3. The script keeps running!
4. You can click on Terminal in the Dock to check on it anytime

### 6.2 What the Script Does

Every 2-15 minutes (random), it will:
1. Check if Teams is running
2. Bring Teams window to the front
3. Wait a random amount of time
4. Repeat

You can keep working on other things. The script runs quietly in the background.

## Step 7: Stopping the Script

When you're done (end of workday):

1. Click on **Terminal** in your Dock to bring it up
2. Press **Control + C** (hold Control, then press C)
3. You'll see "Stopping script..."
4. Close Terminal with **Command (⌘) + Q**

## Running It Again Later

Next time you need it:

1. Open Terminal (Spotlight > type "terminal")
2. Navigate to the folder:
   ```bash
   cd ~/Downloads/teams-keep-active
   ```
   (Or wherever you put the folder)
3. Run the script:
   ```bash
   python3 keep_teams_active_mac.py
   ```
4. Done!

**Pro Tip:** You can press the **up arrow** in Terminal to see previous commands. This saves you from typing the same thing again!

## Troubleshooting

### "Teams is not running. Please start Teams."

**Problem:** Teams isn't open or the script can't find it.

**Solutions:**
- Open Microsoft Teams
- Make sure you're logged in
- Make sure it's not just in the menu bar - open the actual window

### "Could not activate Teams window"

**Problem:** Accessibility permissions aren't granted.

**Solutions:**
- Go to Step 3 and carefully follow all the steps
- Remove Terminal from Accessibility and add it again
- Restart your Mac
- Try running Terminal as: Right-click Terminal > Open

### "python3: command not found"

**Problem:** Python isn't installed or not accessible.

**Solutions:**
- Try `python --version` instead of `python3`
- Install Python from https://www.python.org/downloads/
- After installing, restart Terminal

### "Permission denied"

**Problem:** The script file doesn't have permission to run.

**Solutions:**
1. In Terminal, navigate to the script folder
2. Run: `chmod +x keep_teams_active_mac.py`
3. Try running the script again

### Script Stops Working

**Problem:** Terminal closed or script stopped.

**Solutions:**
- Just run it again with the commands from Step 5
- Check that Teams is still running
- Check that your Mac didn't go to sleep

### Mac Goes to Sleep

**Problem:** Your Mac sleep settings might interfere.

**Solutions:**
1. Go to **System Preferences/Settings** > **Energy Saver** (or **Battery**)
2. Set "Turn display off after" to a longer time
3. Uncheck "Put hard disks to sleep when possible"
4. Consider using a utility like Amphetamine (free in App Store) to keep Mac awake during work

## Tips for Using This Tool

1. **Start it at the beginning of your workday**
   - Open Teams first, then run the script

2. **Keep Terminal minimized**
   - Minimize it to the Dock, don't quit it

3. **You can still use your Mac normally**
   - The script only briefly activates Teams
   - Continue working on other apps

4. **Remember to stop it at the end of the day**
   - Press Control+C in Terminal

5. **If Teams crashes or you restart it**
   - Stop the script (Control+C)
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

## Optional: Run Automatically on Login

If you want the script to start automatically when you log in:

### Using Automator (Recommended)

1. Open **Automator** (Spotlight > type "automator")
2. Choose **Application**
3. Find **"Run Shell Script"** in the left panel
4. Drag it to the right panel
5. In the text box, paste:
   ```bash
   cd ~/Downloads/teams-keep-active
   /usr/bin/python3 keep_teams_active_mac.py
   ```
   (Adjust the path if your folder is elsewhere)
6. Save as "TeamsKeepActive" in your Applications folder
7. Go to **System Preferences** > **Users & Groups** > **Login Items**
8. Click **+** and add the TeamsKeepActive app

Now it will start automatically when you log in!

## Need More Help?

If you're still stuck:
1. Make sure you followed each step exactly
2. Restart your Mac and try again
3. Make sure Teams is installed and working normally
4. Double-check the Accessibility permissions (Step 3)
5. Try searching online for "Mac Terminal accessibility permissions"

Remember: This tool is meant to help during legitimate work hours when you're actually at your desk and available!
