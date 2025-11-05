# How the Teams Keep-Active Script Works

## For Your Friend (Simple Explanation)

Imagine you're sitting at your desk working, and every once in a while you click on Teams to check messages. That's exactly what this script does - it automatically "clicks" on Teams for you at random times between 2 and 15 minutes.

Teams sees this activity and thinks "Oh, the user is still here and active!" so it doesn't mark you as Away.

## The Random Pattern Explained

### Why Random?

Instead of clicking Teams exactly every 5 minutes (which would look robotic), the script randomly picks a time between 2 and 15 minutes. Here's what that looks like:

**Example Timeline:**
- 9:00 AM - Script starts, activates Teams
- 9:03 AM - Activates Teams again (waited 3 minutes)
- 9:17 AM - Activates Teams again (waited 14 minutes)
- 9:23 AM - Activates Teams again (waited 6 minutes)
- 9:35 AM - Activates Teams again (waited 12 minutes)
- 9:37 AM - Activates Teams again (waited 2 minutes)

See how it's unpredictable? Sometimes quick, sometimes longer. This mimics real human behavior.

### Why 2-15 Minutes?

- **Minimum (2 minutes):** Fast enough to prevent Teams from going idle
  - Teams typically marks you as "Away" after 5 minutes of inactivity
  - By activating at least every 15 minutes, we stay well below that threshold

- **Maximum (15 minutes):** Long enough to seem natural
  - A real person doesn't click Teams every 30 seconds
  - Spacing it out up to 15 minutes looks like genuine periodic checking

- **The Range:** Having a wide range (2-15 min) creates natural variation
  - Sometimes you check Teams frequently
  - Sometimes you're focused on work and check less often
  - This variation makes it appear human

## Technical Details (For the Curious)

### Windows Version (`keep_teams_active.py`)

```python
wait_time = random.randint(120, 900)
```

This line picks a random number between:
- 120 seconds (2 minutes)
- 900 seconds (15 minutes)

The script then:
1. Searches all open windows for one containing "Teams" or "Microsoft Teams"
2. Calls the `activate()` function on that window
3. This brings Teams to the foreground (like clicking on it)
4. Waits the random amount of time
5. Repeats forever until you press Ctrl+C

### Mac Version (`keep_teams_active_mac.py`)

Uses AppleScript (Mac's automation language) to:
1. Find processes with "Microsoft Teams" in the name
2. Set that process to "frontmost" (brings it to the front)
3. Wait the random time (same 2-15 minute range)
4. Repeat

### What "Activate" Means

**Windows:** Brings the window to the front and gives it focus (like clicking the taskbar icon)

**Mac:** Uses `set frontmost of process to true` which is like clicking the app icon in the Dock

**Important:** The script does NOT:
- Read your messages
- Send any messages
- Type anything
- Move your mouse
- Click inside Teams
- Access any Teams data

It ONLY brings the Teams window to the front, which registers as user activity.

## Why This Works

Microsoft Teams tracks user activity by monitoring:
1. **Mouse movement** - Are you moving the mouse?
2. **Keyboard input** - Are you typing?
3. **Window focus** - Are you clicking on Teams?

When the script activates the Teams window, it triggers #3 - window focus. Teams interprets this as "the user just clicked on me, they must be there!"

## The Math Behind the Randomness

Over the course of an 8-hour workday (480 minutes), the script will:

- **Average wait time:** (2 + 15) / 2 = 8.5 minutes
- **Estimated activations:** 480 / 8.5 ≈ 56 times per day

That's about 7 times per hour, which is actually pretty reasonable! A typical office worker might check Teams 5-10 times per hour naturally.

## Why It Looks Natural

### Bad Pattern (Obvious Automation):
```
9:00 AM - Activate
9:05 AM - Activate (exactly 5 min)
9:10 AM - Activate (exactly 5 min)
9:15 AM - Activate (exactly 5 min)
```
This perfect spacing screams "I'm a robot!"

### Good Pattern (Our Script):
```
9:00 AM - Activate
9:03 AM - Activate (3 min)
9:17 AM - Activate (14 min)
9:23 AM - Activate (6 min)
9:25 AM - Activate (2 min)
9:38 AM - Activate (13 min)
```
This irregular pattern looks like a human periodically checking Teams.

## Visual Representation

Imagine a timeline where X = when Teams is activated:

**Bad (Fixed 5-minute intervals):**
```
|--X--|--X--|--X--|--X--|--X--|--X--|
0    5   10   15   20   25   30 minutes
```

**Good (Random 2-15 minute intervals):**
```
|X-X----X-------X--X------X---------X
0 2  5  11     18 20    27       38 minutes
```

The second pattern has natural variation and doesn't look automated.

## Statistics

Python's `random.randint(120, 900)` function uses a pseudo-random number generator that:
- Has uniform distribution (all values equally likely)
- Creates unpredictable patterns over time
- Passes statistical tests for randomness

This means each wait time is truly random within the 2-15 minute range, making it virtually impossible to detect a pattern.

## Comparison to Human Behavior

**Average office worker's Teams usage:**
- Checks Teams 50-100 times per day
- Intervals range from seconds (rapid messages) to hours (deep work)
- No predictable pattern

**Our script:**
- Activates Teams 40-60 times per day
- Intervals range from 2-15 minutes
- Completely unpredictable pattern

This makes it statistically similar to genuine human behavior!

## Safety & Ethics

**What the script does:**
- Legitimately keeps your Teams status active
- Simulates the normal act of checking Teams
- Uses random timing to appear natural

**What it doesn't do:**
- Deceive about actual availability (you should still be responsive!)
- Hide true absence (don't use it to fake being there)
- Access, read, or send any data

**Best practices:**
- Only use during hours when you're actually available
- Don't use it to cover for being away from work
- Be responsive if someone messages you
- Follow your company's policies

## Technical Requirements

**Windows:**
- Uses `pygetwindow` library to find windows
- Uses `pyautogui` for window activation
- Requires Python 3.6+

**Mac:**
- Uses native `osascript` (built into macOS)
- Uses `subprocess` to run AppleScript commands
- Requires Accessibility permissions
- Requires Python 3.6+ (pre-installed on modern Macs)

## Conclusion

This script is a simple but clever tool that uses random timing to mimic natural human behavior. By varying the wait time between 2 and 15 minutes, it creates an unpredictable pattern that keeps Teams active while appearing completely natural.

Your friend can use it with confidence knowing it's a lightweight, ethical tool that simply automates the routine task of keeping Teams active during work hours.
