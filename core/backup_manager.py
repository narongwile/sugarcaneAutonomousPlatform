# core/backup_manager.py
import shutil
import os
import logging
from datetime import datetime, timedelta
import asyncio

class BackupManager:
    def __init__(self, data_dir='data', backup_dir='backups'):
        self.data_dir = data_dir
        self.backup_dir = backup_dir
        self.ensure_backup_directory()
        
    def ensure_backup_directory(self):
        """Create backup directory if not exists"""
        os.makedirs(self.backup_dir, exist_ok=True)
    
    async def automated_backup_schedule(self):
        """Run automated backups on schedule"""
        while True:
            try:
                # Full backup daily at 2 AM
                now = datetime.now()
                if now.hour == 2 and now.minute == 0:
                    await self.create_full_backup()
                
                # Incremental backup every 4 hours
                if now.hour % 4 == 0 and now.minute == 0:
                    await self.create_incremental_backup()
                
                # Clean old backups weekly
                if now.weekday() == 0 and now.hour == 3:
                    await self.cleanup_old_backups()
                
            except Exception as e:
                logging.error(f"Backup task error: {e}")
            
            await asyncio.sleep(60)  # Check every minute
    
    async def create_full_backup(self):
        """Create complete database backup"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_name = f"full_backup_{timestamp}.db"
        backup_path = os.path.join(self.backup_dir, backup_name)
        
        try:
            import sqlite3
            
            # Use SQLite backup API for safe online backup
            source_db = sqlite3.connect(f'{self.data_dir}/local.db')
            backup_db = sqlite3.connect(backup_path)
            
            with backup_db:
                source_db.backup(backup_db)
            
            source_db.close()
            backup_db.close()
            
            # Compress backup
            shutil.make_archive(backup_path, 'gzip', self.backup_dir, backup_name)
            os.remove(backup_path)
            
            logging.info(f"Full backup created: {backup_name}.gz")
            
            # Also backup images directory
            await self.backup_images_directory(timestamp)
            
        except Exception as e:
            logging.error(f"Full backup failed: {e}")
    
    async def create_incremental_backup(self):
        """Create incremental backup of recent transactions"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_name = f"incremental_{timestamp}.sql"
        backup_path = os.path.join(self.backup_dir, backup_name)
        
        try:
            import sqlite3
            
            conn = sqlite3.connect(f'{self.data_dir}/local.db')
            
            # Export recent transactions (last 4 hours)
            four_hours_ago = datetime.now() - timedelta(hours=4)
            
            with open(backup_path, 'w') as f:
                for line in conn.iterdump():
                    f.write(f'{line}\n')
            
            conn.close()
            
            logging.info(f"Incremental backup created: {backup_name}")
            
        except Exception as e:
            logging.error(f"Incremental backup failed: {e}")
    
    async def cleanup_old_backups(self):
        """Remove backups older than retention period"""
        retention_days = 30
        cutoff_date = datetime.now() - timedelta(days=retention_days)
        
        try:
            for filename in os.listdir(self.backup_dir):
                file_path = os.path.join(self.backup_dir, filename)
                
                if os.path.isfile(file_path):
                    file_time = datetime.fromtimestamp(os.path.getmtime(file_path))
                    
                    if file_time < cutoff_date:
                        os.remove(file_path)
                        logging.info(f"Removed old backup: {filename}")
            
        except Exception as e:
            logging.error(f"Backup cleanup failed: {e}")
    
    async def restore_from_backup(self, backup_file: str):
        """Restore database from backup file"""
        try:
            import sqlite3
            
            # Create backup of current database before restore
            current_backup = f"{self.data_dir}/pre_restore_{datetime.now():%Y%m%d_%H%M%S}.db"
            shutil.copy(f'{self.data_dir}/local.db', current_backup)
            
            # Restore from backup
            backup_path = os.path.join(self.backup_dir, backup_file)
            
            if backup_file.endswith('.gz'):
                shutil.unpack_archive(backup_path, self.backup_dir)
                restored_db = backup_path.replace('.gz', '')
            else:
                restored_db = backup_path
            
            shutil.copy(restored_db, f'{self.data_dir}/local.db')
            
            logging.info(f"Database restored from: {backup_file}")
            return True
            
        except Exception as e:
            logging.error(f"Database restore failed: {e}")
            return False