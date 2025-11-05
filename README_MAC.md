# Teams Keep-Active Script (Mac Version)

A simple Python script that keeps your Microsoft Teams window active by periodically bringing it to the foreground at random intervals. This prevents Teams from showing you as "Away" during work hours.

## What's Included

- `keep_teams_active_mac.py` - The main script for Mac
- `README_MAC.md` - This file with setup instructions

## Prerequisites

- macOS
- Python 3.6 or higher (usually pre-installed on Mac)
- Microsoft Teams installed and running

## Installation & Setup

### Step 1: Check Python Installation

1. Open Terminal (Applications > Utilities > Terminal)
2. Check if Python 3 is installed:
   ```bash
   python3 --version
   ```
3. You should see something like "Python 3.x.x"
4. If not installed, install it from https://www.python.org/downloads/

### Step 2: Grant Accessibility Permissions

**This is important for the script to work!**

1. Open **System Preferences** (or System Settings on newer macOS)
2. Go to **Security & Privacy** > **Privacy** tab
3. Select **Accessibility** from the left sidebar
4. Click the lock icon to make changes (enter your password)
5. Find **Terminal** (or **iTerm** if you use that) in the list
6. Check the box next to it to grant permission
7. If Terminal isn't in the list, click the **+** button and add it from Applications > Utilities

### Step 3: Run the Script

1. Open Terminal
2. Navigate to the folder where you extracted these files:
   ```bash
   cd ~/Downloads/teams-keep-active
   ```
   (adjust the path to wherever you extracted the files)

3. Make sure Microsoft Teams is running

4. Run the script:
   ```bash
   python3 keep_teams_active_mac.py
   ```

5. You should see output like:
   ```
   Starting Teams Keep-Active Script for Mac...
   Press Ctrl+C to stop

   [10:30:45] Teams window activated
   Waiting 245 seconds until next activation...
   ```

## How It Works

- The script checks if Microsoft Teams is running
- Every 2-15 minutes (random interval), it brings Teams to the foreground using AppleScript
- This activity prevents Teams from marking you as "Away"
- Wide random intervals (2-15 min) make the behavior appear very natural and unpredictable

## Stopping the Script

- Press `Ctrl+C` in the Terminal window to stop the script
- Close the Terminal window

## Tips

- Keep the Terminal window open but you can minimize it
- Make sure Teams is actually open before starting the script
- The script will print messages showing when it activates Teams
- If you see "Teams is not running", make sure Teams is open

## Troubleshooting

**"Could not activate Teams window"**
- Check that you've granted Accessibility permissions to Terminal
- Make sure Microsoft Teams is running
- Try quitting and restarting both Teams and the script

**"Permission denied" or accessibility errors**
- Go back to Step 2 and ensure Terminal has Accessibility permissions
- You may need to restart Terminal after granting permissions

**Script doesn't seem to work**
- Check Activity Monitor to confirm Teams is running
- Try running the script with `sudo python3 keep_teams_active_mac.py` (you'll need to enter your password)
- Make sure you're using Python 3, not Python 2

**"Teams is not running"**
- Make sure Microsoft Teams is actually open
- Check if the process name is different - open Activity Monitor and search for "Teams"

## Running on Startup (Optional)

If you want the script to run automatically when you log in:

1. Open **Automator** (Applications > Automator)
2. Create a new **Application**
3. Add a **Run Shell Script** action
4. Paste this (adjust the path):
   ```bash
   cd ~/Downloads/teams-keep-active
   /usr/bin/python3 keep_teams_active_mac.py
   ```
5. Save as "TeamsKeepActive" in Applications
6. Go to System Preferences > Users & Groups > Login Items
7. Click **+** and add the TeamsKeepActive app

## Important Notes

- This is for legitimate use to prevent auto-away during active work hours
- The script only activates the Teams window, it doesn't send messages or perform other actions
- You should still be available and responsive during work hours
- Some organizations may have policies about such tools - use responsibly
- Mac security features require explicit permission for automation scripts

## Support

If you encounter any issues, check that:
1. Python 3 is properly installed
2. Terminal has Accessibility permissions in System Preferences
3. Microsoft Teams is running
4. You're running the script from the correct folder
