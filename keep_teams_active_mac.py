import time
import random
import subprocess
import sys

def find_teams_process():
    """Check if Microsoft Teams is running on Mac."""
    try:
        # Check for Teams process
        result = subprocess.run(
            ['pgrep', '-f', 'Microsoft Teams'],
            capture_output=True,
            text=True
        )
        return bool(result.stdout.strip())
    except Exception as e:
        print(f"Error checking for Teams: {e}")
        return False

def activate_teams():
    """Activate Teams window using AppleScript."""
    applescript = '''
    tell application "System Events"
        set teamsList to (name of processes whose name contains "Microsoft Teams")
        if length of teamsList > 0 then
            set frontmost of first process whose name contains "Microsoft Teams" to true
            return true
        else
            return false
        end if
    end tell
    '''

    try:
        result = subprocess.run(
            ['osascript', '-e', applescript],
            capture_output=True,
            text=True,
            timeout=5
        )
        return 'true' in result.stdout.lower()
    except Exception as e:
        print(f"Error activating Teams: {e}")
        return False

def keep_teams_active():
    """Keep Teams window active by activating it at random intervals."""
    print("Starting Teams Keep-Active Script for Mac...")
    print("Press Ctrl+C to stop")
    print()

    # Check for accessibility permissions
    print("Note: You may need to grant accessibility permissions to Terminal/iTerm")
    print("Go to System Preferences > Security & Privacy > Privacy > Accessibility")
    print()

    while True:
        try:
            # Check if Teams is running
            if not find_teams_process():
                print(f"[{time.strftime('%H:%M:%S')}] Teams is not running. Please start Teams.")
                time.sleep(30)
                continue

            # Activate Teams window
            success = activate_teams()

            if success:
                print(f"[{time.strftime('%H:%M:%S')}] Teams window activated")
            else:
                print(f"[{time.strftime('%H:%M:%S')}] Could not activate Teams window")

            # Wait for a random interval between 2-15 minutes
            wait_time = random.randint(120, 900)
            minutes = wait_time // 60
            seconds = wait_time % 60
            print(f"Waiting {minutes} minutes and {seconds} seconds until next activation...")
            print()
            time.sleep(wait_time)

        except KeyboardInterrupt:
            print("\nStopping script...")
            break
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(60)

if __name__ == "__main__":
    keep_teams_active()
