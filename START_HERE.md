# Teams Keep-Active Tool

## Welcome!

This package contains scripts to keep Microsoft Teams active and prevent it from showing you as "Away" during work hours.

## Quick Start Guide

### For Windows Users:
1. Read the **README.md** file
2. Use the **keep_teams_active.py** script
3. Install dependencies: `pip install -r requirements.txt`

### For Mac Users:
1. Read the **README_MAC.md** file
2. Use the **keep_teams_active_mac.py** script
3. No additional dependencies needed (uses built-in Python)

## What's in This Package

```
teams-keep-active/
├── START_HERE.md              ← You are here!
├── README.md                  ← Windows instructions
├── README_MAC.md              ← Mac instructions
├── keep_teams_active.py       ← Windows script
├── keep_teams_active_mac.py   ← Mac script
└── requirements.txt           ← Windows dependencies
```

## Choose Your Operating System

**Windows Users:** Follow the instructions in [README.md](README.md)

**Mac Users:** Follow the instructions in [README_MAC.md](README_MAC.md)

## Important Notes

- This tool is for legitimate use during work hours
- It only brings the Teams window to the foreground periodically
- Random intervals (2-5 minutes) make it appear natural
- You should still be available and responsive during work hours
- Check your organization's policies before using

## How It Works

1. The script runs in the background
2. Every 2-15 minutes (random), it activates the Teams window
3. This prevents Teams from marking you as "Away"
4. The wide time range (2-15 min) makes it appear very natural
5. Press Ctrl+C to stop the script anytime

## Need Help?

1. Make sure you're following the instructions for your operating system
2. Check that Microsoft Teams is actually running
3. Ensure you have the required permissions (especially on Mac)
4. Read the Troubleshooting section in your OS-specific README

## Privacy & Ethics

This tool:
- ✅ Keeps Teams window active (legitimate automation)
- ✅ Helps prevent unintended "Away" status
- ✅ Uses random intervals to appear natural
- ❌ Does NOT read your messages
- ❌ Does NOT send messages
- ❌ Does NOT record any data
- ❌ Does NOT hide actual inactivity

Use responsibly and in accordance with your workplace policies.
