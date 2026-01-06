# reports/report_generator.py
from datetime import datetime, timedelta
import pandas as pd
from typing import Dict, List
import matplotlib.pyplot as plt
import io
import base64

class ReportGenerator:
    def __init__(self, db_connection):
        self.db = db_connection
    
    async def generate_daily_report(self, date: datetime) -> Dict:
        """Generate daily weighing report"""
        start_date = date.replace(hour=0, minute=0, second=0)
        end_date = start_date + timedelta(days=1)
        
        cursor = self.db.execute("""
            SELECT 
                COUNT(*) as total_transactions,
                SUM(net_weight) as total_net_weight,
                AVG(net_weight) as avg_net_weight,
                MIN(net_weight) as min_net_weight,
                MAX(net_weight) as max_net_weight,
                COUNT(DISTINCT farmer_id) as unique_farmers
            FROM weighing_records
            WHERE status = 'completed'
                AND created_at >= ?
                AND created_at < ?
        """, (start_date, end_date))
        
        summary = cursor.fetchone()
        
        # Get hourly distribution
        cursor = self.db.execute("""
            SELECT 
                strftime('%H', created_at) as hour,
                COUNT(*) as transaction_count,
                SUM(net_weight) as total_weight
            FROM weighing_records
            WHERE status = 'completed'
                AND created_at >= ?
                AND created_at < ?
            GROUP BY hour
            ORDER BY hour
        """, (start_date, end_date))
        
        hourly_data = cursor.fetchall()
        
        # Get top farmers
        cursor = self.db.execute("""
            SELECT 
                f.name,
                COUNT(*) as trip_count,
                SUM(w.net_weight) as total_weight
            FROM weighing_records w
            JOIN farmers f ON w.farmer_id = f.id
            WHERE w.status = 'completed'
                AND w.created_at >= ?
                AND w.created_at < ?
            GROUP BY w.farmer_id
            ORDER BY total_weight DESC
            LIMIT 10
        """, (start_date, end_date))
        
        top_farmers = cursor.fetchall()
        
        return {
            'date': date.strftime('%Y-%m-%d'),
            'summary': {
                'total_transactions': summary[0] or 0,
                'total_net_weight_kg': summary[1] or 0,
                'avg_net_weight_kg': summary[2] or 0,
                'min_net_weight_kg': summary[3] or 0,
                'max_net_weight_kg': summary[4] or 0,
                'unique_farmers': summary[5] or 0
            },
            'hourly_distribution': [
                {
                    'hour': hour,
                    'transaction_count': count,
                    'total_weight_kg': weight
                }
                for hour, count, weight in hourly_data
            ],
            'top_farmers': [
                {
                    'name': name,
                    'trip_count': trips,
                    'total_weight_kg': weight
                }
                for name, trips, weight in top_farmers
            ]
        }
    
    async def generate_monthly_report(self, year: int, month: int) -> Dict:
        """Generate monthly summary report"""
        start_date = datetime(year, month, 1)
        if month == 12:
            end_date = datetime(year + 1, 1, 1)
        else:
            end_date = datetime(year, month + 1, 1)
        
        # Daily aggregation
        cursor = self.db.execute("""
            SELECT 
                DATE(created_at) as day,
                COUNT(*) as transaction_count,
                SUM(net_weight) as total_weight,
                COUNT(DISTINCT farmer_id) as farmer_count
            FROM weighing_records
            WHERE status = 'completed'
                AND created_at >= ?
                AND created_at < ?
            GROUP BY day
            ORDER BY day
        """, (start_date, end_date))
        
        daily_data = cursor.fetchall()
        
        # Monthly summary
        cursor = self.db.execute("""
            SELECT 
                COUNT(*) as total_transactions,
                SUM(net_weight) as total_weight,
                AVG(net_weight) as avg_weight,
                COUNT(DISTINCT farmer_id) as total_farmers
            FROM weighing_records
            WHERE status = 'completed'
                AND created_at >= ?
                AND created_at < ?
        """, (start_date, end_date))
        
        summary = cursor.fetchone()
        
        return {
            'year': year,
            'month': month,
            'summary': {
                'total_transactions': summary[0] or 0,
                'total_weight_kg': summary[1] or 0,
                'avg_weight_kg': summary[2] or 0,
                'total_farmers': summary[3] or 0
            },
            'daily_data': [
                {
                    'date': day,
                    'transactions': count,
                    'total_weight_kg': weight,
                    'farmers': farmer_count
                }
                for day, count, weight, farmer_count in daily_data
            ]
        }
    
    async def generate_farmer_report(self, farmer_id: int, start_date: datetime, end_date: datetime) -> Dict:
        """Generate report for specific farmer"""
        cursor = self.db.execute("""
            SELECT 
                f.name,
                f.phone,
                COUNT(*) as total_trips,
                SUM(w.net_weight) as total_weight,
                AVG(w.net_weight) as avg_weight,
                MIN(w.created_at) as first_delivery,
                MAX(w.created_at) as last_delivery
            FROM weighing_records w
            JOIN farmers f ON w.farmer_id = f.id
            WHERE w.farmer_id = ?
                AND w.status = 'completed'
                AND w.created_at >= ?
                AND w.created_at < ?
            GROUP BY w.farmer_id
        """, (farmer_id, start_date, end_date))
        
        summary = cursor.fetchone()
        
        if not summary:
            return None
        
        # Get individual transactions
        cursor = self.db.execute("""
            SELECT 
                created_at,
                license_plate,
                first_weight,
                second_weight,
                net_weight
            FROM weighing_records
            WHERE farmer_id = ?
                AND status = 'completed'
                AND created_at >= ?
                AND created_at < ?
            ORDER BY created_at DESC
        """, (farmer_id, start_date, end_date))
        
        transactions = cursor.fetchall()
        
        return {
            'farmer': {
                'id': farmer_id,
                'name': summary[0],
                'phone': summary[1]
            },
            'period': {
                'start_date': start_date.isoformat(),
                'end_date': end_date.isoformat()
            },
            'summary': {
                'total_trips': summary[2],
                'total_weight_kg': summary[3],
                'avg_weight_kg': summary[4],
                'first_delivery': summary[5],
                'last_delivery': summary[6]
            },
            'transactions': [
                {
                    'date': date,
                    'license_plate': plate,
                    'first_weight_kg': first_w,
                    'second_weight_kg': second_w,
                    'net_weight_kg': net_w
                }
                for date, plate, first_w, second_w, net_w in transactions
            ]
        }
    
    async def export_to_csv(self, report_data: Dict, report_type: str) -> str:
        """Export report data to CSV file"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"reports/{report_type}_{timestamp}.csv"
        
        if report_type == 'daily':
            df = pd.DataFrame(report_data['hourly_distribution'])
        elif report_type == 'monthly':
            df = pd.DataFrame(report_data['daily_data'])
        elif report_type == 'farmer':
            df = pd.DataFrame(report_data['transactions'])
        
        df.to_csv(filename, index=False, encoding='utf-8-sig')
        return filename
    
    async def generate_chart(self, data: List[Dict], chart_type: str) -> str:
        """Generate chart and return base64 encoded image"""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        if chart_type == 'hourly_distribution':
            hours = [d['hour'] for d in data]
            weights = [d['total_weight_kg'] for d in data]
            ax.bar(hours, weights)
            ax.set_xlabel('ชั่วโมง')
            ax.set_ylabel('น้ำหนักรวม (kg)')
            ax.set_title('การกระจายน้ำหนักตามช่วงเวลา')
        
        elif chart_type == 'daily_trend':
            dates = [d['date'] for d in data]
            weights = [d['total_weight_kg'] for d in data]
            ax.plot(dates, weights, marker='o')
            ax.set_xlabel('วันที่')
            ax.set_ylabel('น้ำหนักรวม (kg)')
            ax.set_title('แนวโน้มน้ำหนักรายวัน')
            plt.xticks(rotation=45)
        
        plt.tight_layout()
        
        # Convert to base64
        buffer = io.BytesIO()
        plt.savefig(buffer, format='png')
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.read()).decode()
        plt.close()
        
        return f"data:image/png;base64,{image_base64}"