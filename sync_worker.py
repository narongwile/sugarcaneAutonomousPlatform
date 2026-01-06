# sync_worker.py
import asyncio
import aiohttp
from datetime import datetime

class BackgroundSyncWorker:
    def __init__(self, local_db_path, cloud_api_url):
        self.local_db = local_db_path
        self.cloud_api = cloud_api_url
        self.sync_interval = 30  # seconds
        
    async def sync_loop(self):
        while True:
            try:
                if await self.check_internet_connection():
                    await self.sync_pending_records()
                    await self.sync_farmer_data()
            except Exception as e:
                logging.error(f"Sync error: {e}")
            
            await asyncio.sleep(self.sync_interval)
    
    async def sync_pending_records(self):
        # Fetch unsynced records from local DB
        records = self.get_unsynced_records()
        
        async with aiohttp.ClientSession() as session:
            for record in records:
                try:
                    async with session.post(
                        f"{self.cloud_api}/api/weighing",
                        json=record,
                        timeout=10
                    ) as response:
                        if response.status == 200:
                            self.mark_as_synced(record['uuid'])
                except Exception as e:
                    self.increment_retry_count(record['uuid'])