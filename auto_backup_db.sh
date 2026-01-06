#!/bin/bash
# auto_backup_db.sh
# Push local.db to GitHub at scheduled times
# ตั้งค่า cron: 30 10,13 * * * /home/admin/sugarcaneAutonomousPlatform/auto_backup_db.sh

set -e

# Configuration
REPO_DIR="/home/admin/sugarcaneAutonomousPlatform"
DB_FILE="data/local.db"
BRANCH="main"

# Change to repo directory
cd "$REPO_DIR"

# Get current datetime for commit message
DATETIME=$(TZ='Asia/Bangkok' date '+%Y-%m-%d %H:%M')

# Check if there are changes
if git diff --quiet "$DB_FILE" 2>/dev/null; then
    echo "[$DATETIME] No changes in $DB_FILE"
    exit 0
fi

# Git operations
echo "[$DATETIME] Pushing $DB_FILE to GitHub..."

git add "$DB_FILE"
git commit -m "🔄 Auto backup: $DATETIME"
git push origin "$BRANCH"

echo "[$DATETIME] ✅ Backup complete!"

# Log to file
echo "[$DATETIME] Backup pushed successfully" >> "$REPO_DIR/logs/db_backup.log"
