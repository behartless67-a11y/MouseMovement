import pyautogui
import time
import random
import pygetwindow as gw

def find_teams_window():
    """Find the Microsoft Teams window."""
    windows = gw.getWindowsWithTitle('Teams')
    if not windows:
        windows = gw.getWindowsWithTitle('Microsoft Teams')
    return windows[0] if windows else None

def keep_teams_active():
    """Keep Teams window active by clicking it at random intervals."""
    print("Starting Teams Keep-Active Script...")
    print("Press Ctrl+C to stop")

    while True:
        try:
            # Find Teams window
            teams_window = find_teams_window()

            if teams_window:
                # Activate the window (bring it to front)
                teams_window.activate()
                print(f"[{time.strftime('%H:%M:%S')}] Teams window activated")
            else:
                print(f"[{time.strftime('%H:%M:%S')}] Teams window not found")

            # Wait for a random interval between 2-15 minutes
            wait_time = random.randint(120, 900)
            minutes = wait_time // 60
            seconds = wait_time % 60
            print(f"Waiting {minutes} minutes and {seconds} seconds until next activation...")
            time.sleep(wait_time)

        except KeyboardInterrupt:
            print("\nStopping script...")
            break
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(60)

if __name__ == "__main__":
    keep_teams_active()
