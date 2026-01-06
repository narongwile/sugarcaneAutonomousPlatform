# reports/dashboard_analytics.py
from datetime import datetime, timedelta
from typing import Dict, Any, List

class DashboardAnalytics:
    def __init__(self, db_connection):
        self.db = db_connection
    
    async def get_realtime_stats(self) -> Dict[str, Any]:
        """Get real-time statistics for dashboard"""
        now = datetime.now()
        today_start = now.replace(hour=0, minute=0, second=0)
        
        # Today's statistics
        cursor = self.db.execute("""
            SELECT 
                COUNT(*) as today_transactions,
                SUM(net_weight) as today_weight,
                COUNT(DISTINCT farmer_id) as today_farmers
            FROM weighing_records
            WHERE status = 'completed'
                AND created_at >= ?
        """, (today_start,))
        
        today_stats = cursor.fetchone()
        
        # This week statistics
        week_start = today_start - timedelta(days=today_start.weekday())
        cursor = self.db.execute("""
            SELECT 
                COUNT(*) as week_transactions,
                SUM(net_weight) as week_weight
            FROM weighing_records
            WHERE status = 'completed'
                AND created_at >= ?
        """, (week_start,))
        
        week_stats = cursor.fetchone()
        
        # This month statistics
        month_start = now.replace(day=1, hour=0, minute=0, second=0)
        cursor = self.db.execute("""
            SELECT 
                COUNT(*) as month_transactions,
                SUM(net_weight) as month_weight
            FROM weighing_records
            WHERE status = 'completed'
                AND created_at >= ?
        """, (month_start,))
        
        month_stats = cursor.fetchone()
        
        # Pending sync count
        cursor = self.db.execute("""
            SELECT COUNT(*) 
            FROM weighing_records 
            WHERE sync_status = 'not_synced'
        """)
        pending_sync = cursor.fetchone()[0]
        
        return {
            'today': {
                'transactions': today_stats[0] or 0,
                'total_weight_kg': today_stats[1] or 0,
                'farmers': today_stats[2] or 0
            },
            'week': {
                'transactions': week_stats[0] or 0,
                'total_weight_kg': week_stats[1] or 0
            },
            'month': {
                'transactions': month_stats[0] or 0,
                'total_weight_kg': month_stats[1] or 0
            },
            'sync': {
                'pending_records': pending_sync
            },
            'timestamp': now.isoformat()
        }
    
    async def get_performance_metrics(self) -> Dict[str, Any]:
        """Get system performance metrics"""
        # Average weighing time
        cursor = self.db.execute("""
            SELECT 
                AVG(CAST((julianday(second_weight_time) - julianday(first_weight_time)) * 24 * 60 AS INTEGER)) as avg_minutes
            FROM weighing_records
            WHERE status = 'completed'
                AND first_weight_time IS NOT NULL
                AND second_weight_time IS NOT NULL
                AND created_at >= date('now', '-7 days')
        """)
        
        avg_time = cursor.fetchone()[0] or 0
        
        # Peak hours
        cursor = self.db.execute("""
            SELECT 
                strftime('%H', created_at) as hour,
                COUNT(*) as count
            FROM weighing_records
            WHERE created_at >= date('now', '-7 days')
            GROUP BY hour
            ORDER BY count DESC
            LIMIT 3
        """)
        
        peak_hours = cursor.fetchall()
        
        return {
            'avg_weighing_time_minutes': round(avg_time, 2),
            'peak_hours': [
                {'hour': hour, 'transactions': count}
                for hour, count in peak_hours
            ]
        }