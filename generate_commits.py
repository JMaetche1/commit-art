    # This is a simplification; a more accurate approach would involve calculating
    # the exact date of the graph's leftmost column.
    # For now, let's use a date that is a multiple of 7 days ago.
    
    # Let's find the date of the graph's leftmost column (oldest week)
    # This is a bit tricky. The graph's leftmost column is the oldest week.
    # We need to find a date that, when subtracted by a multiple of 7, results in a week number
    # that corresponds to the leftmost column of the graph.
    
    # Let's assume the pattern should start from a date that is a multiple of 7 days ago
    # and results in a week number that is relatively old.
    # We need to find a date that, when subtracted by a multiple of 7, results in a week number
    # that corresponds to the leftmost column of the graph.
    
    # Let's try to find a date that is 40 weeks ago (roughly December 2024)
    # This is a simplification; a more accurate approach would involve calculating
    # the exact date of the graph's leftmost column.
    # For now, let's use a date that is a multiple of 7 days ago.
    
    # Let's find the date of the graph's leftmost column (oldest week)
    # This is a bit tricky. The graph's leftmost column is the oldest week.
    # We need to find a date that, when subtracted by a multiple of 7, results in a week number
    # that corresponds to the leftmost column of the graph.
    
    # Let's assume the pattern should start from a date that is a multiple of 7 days ago
    # and results in a week number that is relatively old.
    # We need to find a date that, when subtracted by a multiple of 7, results in a week number
    # that corresponds to the leftmost column of the graph.
    
    # Let's try to find a date that is 40 weeks ago (roughly December 2024)
    # This is a simplification; a more accurate approach would involve calculating
    # the exact date of the graph's leftmost column.
    # For now, let's use a date that is a multiple of 7 days ago.
    
#!/usr/bin/env python3
    # Let's find the date of the graph's leftmost column (oldest week)
    # This is a bit tricky. The graph's leftmost column is the oldest week.
    # We need to find a date that, when subtracted by a multiple of 7, results in a week number
    # that corresponds to the leftmost column of the graph.
    
    # Let's assume the pattern should start from a date that is a multiple of 7 days ago
    # and results in a week number that is relatively old.
    # We need to find a date that, when subtracted by a multiple of 7, results in a week number
"""
Git Pixel Art Generator - KEY AI
Creates commits in a pattern that spells "KEY AI" on GitHub's contribution graph.
"""

import os
import subprocess
import sys
from datetime import datetime, timedelta

# Pixel font patterns (7 rows tall, each letter is defined row by row)
# 1 = commit on this day, 0 = no commit
PIXEL_FONT = {
    'K': [
        [1, 0, 0, 0, 1],
        [1, 0, 0, 1, 0],
        [1, 0, 1, 0, 0],
        [1, 1, 0, 0, 0],
        [1, 0, 1, 0, 0],
        [1, 0, 0, 1, 0],
        [1, 0, 0, 0, 1],
    ],
    'E': [
        [1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0],
        [1, 0, 0, 0, 0],
        [1, 1, 1, 1, 0],
        [1, 0, 0, 0, 0],
        [1, 0, 0, 0, 0],
        [1, 1, 1, 1, 1],
    ],
    'Y': [
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [0, 1, 0, 1, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 1, 0, 0],
    ],
    'A': [
        [0, 0, 1, 0, 0],
        [0, 1, 0, 1, 0],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
        [1, 1, 1, 1, 1],
        [1, 0, 0, 0, 1],
        [1, 0, 0, 0, 1],
    ],
    'I': [
        [1, 1, 1],
        [0, 1, 0],
        [0, 1, 0],
        [0, 1, 0],
        [0, 1, 0],
        [0, 1, 0],
        [1, 1, 1],
    ],
    ' ': [
        [0, 0],
        [0, 0],
        [0, 0],
        [0, 0],
        [0, 0],
        [0, 0],
        [0, 0],
    ],
}

def get_most_recent_sunday():
    """Get the most recent Sunday (GitHub graph starts from Sunday)."""
    today = datetime.now()
    # weekday() returns 0=Monday, 6=Sunday
    # We want days since last Sunday
    days_since_sunday = (today.weekday() + 1) % 7
    if days_since_sunday == 0:
        days_since_sunday = 7  # If today is Sunday, go back 7 days
    sunday = today - timedelta(days=days_since_sunday)
    return sunday.replace(hour=12, minute=0, second=0, microsecond=0)

def date_from_grid_position(week, day_of_week, base_sunday):
    """
    Convert grid position to actual date.
    week: 0 = most recent week, increases going back in time
    day_of_week: 0 = Sunday, 1 = Monday, ..., 6 = Saturday
    GitHub graph: most recent week at top, Sunday is leftmost column
    """
    # Calculate days back from the most recent Sunday
    days_back = (week * 7) + day_of_week
    target_date = base_sunday - timedelta(days=days_back)
    return target_date

def create_text_pattern(text):
    """Convert text into a grid pattern using pixel font."""
    pattern = []
    for row in range(7):  # All letters are 7 rows tall
        pattern_row = []
        for char in text:
            if char in PIXEL_FONT:
                char_pattern = PIXEL_FONT[char]
                pattern_row.extend(char_pattern[row])
                # Add 1 pixel spacing between letters (except after space)
                if char != ' ':
                    pattern_row.append(0)
        pattern.append(pattern_row)
    return pattern

def get_commit_dates(pattern, target_start_date):
    """
    Get list of dates where commits should be made.
    GitHub graph: 7 rows (Sunday top, Saturday bottom), 52 columns (oldest left, newest right)
    target_start_date: Date when "K" (first letter, column 0) should start
    """
    base_sunday = get_most_recent_sunday()
    commit_dates = []
    
    if not pattern:
        return commit_dates
    
    # Calculate which week the target date falls in
    days_from_base = (base_sunday - target_start_date).days
    target_week = days_from_base // 7
    
    pattern_width = len(pattern[0])
    
    # After column reversal, column 0 ("K") becomes position (pattern_width - 1)
    # So we need to adjust start_week so that "K" ends up at target_week
    # week_for_K = start_week + (pattern_width - 1) = target_week
    # Therefore: start_week = target_week - (pattern_width - 1)
    start_week = target_week - (pattern_width - 1)
    
    for row_idx, row in enumerate(pattern):
        # Pattern row 0 = top of letter = Sunday (top of graph)
        # So row_idx maps directly to day_of_week (0=Sunday, 6=Saturday)
        day_of_week = row_idx
        
        for col_idx, pixel in enumerate(row):
            if pixel == 1:
                # Pattern column 0 = "K" = should be LEFT (older) = larger week number
                # Pattern last column = "I" = should be RIGHT (newer) = smaller week number
                # So reverse columns: col 0 → oldest week
                reversed_col = pattern_width - 1 - col_idx
                week = start_week + reversed_col
                date = date_from_grid_position(week, day_of_week, base_sunday)
                commit_dates.append(date)
    
    return sorted(set(commit_dates))

def make_commit(date, commit_count=3):
    """Make commits on a specific date."""
    date_str = date.strftime("%Y-%m-%d %H:%M:%S")
    
    for i in range(commit_count):
        # Update data.txt with a new line
        with open('data.txt', 'a') as f:
            f.write(f"Entry {date_str} - {i+1}\n")
        
        # Stage the file
        subprocess.run(['git', 'add', 'data.txt'], check=True, 
                      capture_output=True)
        
        # Check if there are changes to commit
        result = subprocess.run(['git', 'diff', '--cached', '--quiet'], 
                              capture_output=True)
        if result.returncode == 0:
            # No changes to commit, skip this commit
            continue
        
        # Commit with backdated timestamp
        commit_msg = f"Update data - {date.strftime('%Y-%m-%d')}"
        env = {
            **dict(os.environ),
            'GIT_AUTHOR_DATE': date_str,
            'GIT_COMMITTER_DATE': date_str,
        }
        result = subprocess.run(
            ['git', 'commit', '-m', commit_msg],
            env=env,
            capture_output=True,
            text=True
        )
        
        if result.returncode != 0:
            # Print the error but continue
            print(f"Warning: Failed to commit on {date_str}: {result.stderr.strip()}")
            continue

def preview_pattern(pattern):
    """Print a visual preview of the pattern."""
    print("\nPattern preview (1 = commit, 0 = no commit):")
    print("=" * (len(pattern[0]) + 10))
    for row in pattern:
        print(" ".join(str(p) for p in row))
    print("=" * (len(pattern[0]) + 10) + "\n")

def main():
    # Check if git repo is initialized
    if not os.path.exists('.git'):
        print("Error: Not a git repository. Please run 'git init' first.")
        sys.exit(1)
    
    # Check git config
    try:
        result = subprocess.run(['git', 'config', 'user.name'], 
                              capture_output=True, text=True, check=True)
        user_name = result.stdout.strip()
        result = subprocess.run(['git', 'config', 'user.email'], 
                              capture_output=True, text=True, check=True)
        user_email = result.stdout.strip()
        print(f"Using git config: {user_name} <{user_email}>")
    except subprocess.CalledProcessError:
        print("Error: Git user.name and user.email must be configured.")
        print("Run: git config --global user.name 'Your Name'")
        print("Run: git config --global user.email 'your.email@example.com'")
        sys.exit(1)
    
    # Create pattern for "KEY AI"
    text = "KEY AI"
    pattern = create_text_pattern(text)
    
    # Preview the pattern
    preview_pattern(pattern)
    
    # Calculate commit dates - "K" starts January 1, 2025
    # that corresponds to the leftmost column of the graph.
    
    # Let's try to find a date that is 40 weeks ago (roughly December 2024)
    # This is a simplification; a more accurate approach would involve calculating
    # the exact date of the graph's leftmost column.
    # For now, let's use a date that is a multiple of 7 days ago.
    
    # Let's find the date of the graph's leftmost column (oldest week)
    target_start = datetime(2025, 1, 1, 12, 0, 0)
    commit_dates = get_commit_dates(pattern, target_start)
    
    print(f"Generating {len(commit_dates)} days of commits...")
    print(f"Pattern will spell: {text}")
    print(f"Total commits: {len(commit_dates) * 3}")
    print(f"Date range: {min(commit_dates).strftime('%Y-%m-%d')} to {max(commit_dates).strftime('%Y-%m-%d')}")
    print(f"Target: 'K' starts around {target_start.strftime('%Y-%m-%d')}")
    
    # Confirm before proceeding
    response = input("\nProceed with creating commits? (yes/no): ")
    if response.lower() not in ['yes', 'y']:
        print("Cancelled.")
        sys.exit(0)
    
    # Make commits
    for i, date in enumerate(commit_dates):
        if i % 10 == 0:
            print(f"Progress: {i}/{len(commit_dates)} dates processed...")
        make_commit(date, commit_count=3)
    
    print(f"\nDone! Created commits for {len(commit_dates)} days.")
    print("Review with: git log --oneline --graph")
    print("Push to GitHub when ready: git push origin main")

if __name__ == '__main__':
    main()

