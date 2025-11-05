# Teams Keep-Active Script (Windows Version)

A simple Python script that keeps your Microsoft Teams window active by periodically bringing it to the foreground at random intervals. This prevents Teams from showing you as "Away" during work hours.

## What's Included

- `keep_teams_active.py` - The main script for Windows
- `requirements.txt` - Required Python packages
- `README.md` - This file with setup instructions

## Prerequisites

- Python 3.6 or higher installed on your computer
- Microsoft Teams installed and running

## Installation & Setup

### Step 1: Install Python (if not already installed)

1. Download Python from https://www.python.org/downloads/
2. During installation, **make sure to check "Add Python to PATH"**
3. Complete the installation

### Step 2: Install Required Packages

1. Open Command Prompt (search for "cmd" in Windows)
2. Navigate to the folder where you extracted these files:
   ```
   cd path\to\extracted\folder
   ```
3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

### Step 3: Run the Script

1. Make sure Microsoft Teams is running
2. In the same Command Prompt window, run:
   ```
   python keep_teams_active.py
   ```
3. You should see output like:
   ```
   Starting Teams Keep-Active Script...
   Press Ctrl+C to stop
   [10:30:45] Teams window activated
   Waiting 245 seconds until next activation...
   ```

## How It Works

- The script searches for the Microsoft Teams window
- Every 2-15 minutes (random interval), it brings Teams to the foreground
- This activity prevents Teams from marking you as "Away"
- Wide random intervals (2-15 min) make the behavior appear very natural and unpredictable

## Stopping the Script

- Press `Ctrl+C` in the Command Prompt window to stop the script
- Close the Command Prompt window

## Tips

- Minimize the Command Prompt window - the script will keep running in the background
- Make sure Teams is actually open before starting the script
- The script will print messages showing when it activates Teams
- If you see "Teams window not found", make sure Teams is running

## Troubleshooting

**"Python is not recognized..."**
- Python isn't installed or not added to PATH
- Reinstall Python and check "Add Python to PATH"

**"Teams window not found"**
- Make sure Microsoft Teams is running
- The script looks for windows with "Teams" or "Microsoft Teams" in the title

**Script stops working**
- Check if Teams is still running
- Restart the script if needed

## Important Notes

- This is for legitimate use to prevent auto-away during active work hours
- The script only activates the Teams window, it doesn't send messages or perform other actions
- Your friend should still be available and responsive during work hours
- Some organizations may have policies about such tools - use responsibly

## Support

If you encounter any issues, check that:
1. Python is properly installed
2. Required packages are installed (`pip install -r requirements.txt`)
3. Microsoft Teams is running
4. You're running the script from the correct folder
