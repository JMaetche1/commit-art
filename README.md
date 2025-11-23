# Git Pixel Art: KEY AI

This project creates pixel art on GitHub's contribution graph by strategically placing commits to spell out "KEY AI".

## How It Works

GitHub's contribution graph displays commits in a 7×52 grid:
- **7 columns**: Days of the week (Sunday through Saturday)
- **52 rows**: Weeks of the year (most recent at the top)

By making commits on specific dates, we can create patterns visible on the graph.

## Prerequisites

- Python 3.6 or higher
- Git configured with your name and email:
  ```bash
  git config --global user.name "Your Name"
  git config --global user.email "your.email@example.com"
  ```

## Usage

1. **Initialize the repository** (if not already done):
   ```bash
   git init
   git branch -M main
   ```

2. **Run the script**:
   ```bash
   python generate_commits.py
   ```

3. **Review the commits**:
   ```bash
   git log --oneline --graph
   ```

4. **Push to GitHub** (when ready):
   ```bash
   git remote add origin <your-repo-url>
   git push -u origin main
   ```

## Security

- Uses your existing git user.name and user.email
- Only creates safe, non-sensitive files
- All commits are made locally; you control when to push
- No credentials or sensitive data are stored

## Files

- `generate_commits.py` - Script that generates the commit pattern
- `data.txt` - File modified for each commit
- `README.md` - This file

## Notes

- The script uses backdated commits (via `GIT_AUTHOR_DATE` and `GIT_COMMITTER_DATE`)
- Each "pixel" in the pattern gets 3 commits for visibility
- The pattern appears in the contribution graph after pushing to GitHub

