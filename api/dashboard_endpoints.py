# api/dashboard_endpoints.py
"""
Dashboard API Endpoints for Sugarcane Weighbridge System
Provides statistics, chart data, and summary information for owner dashboard
"""

from fastapi import APIRouter, Depends, Query
from typing import Optional, List
from datetime import datetime, date, timedelta
import sqlite3
import logging

router = APIRouter()

def get_db():
    """Database dependency - creates new connection per request"""
    from config.config_manager import ConfigurationManager
    config = ConfigurationManager()
    db_path = config.get('database.local_db_path', 'data/local.db')
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


@router.get("/dashboard/stats")
async def get_dashboard_stats(db: sqlite3.Connection = Depends(get_db)):
    """
    Get summary statistics for dashboard
    สถิติสรุปสำหรับ Dashboard
    """
    try:
        today = date.today()
        week_start = today - timedelta(days=7)
        month_start = today.replace(day=1)
        
        # Today's stats - convert stored time to localtime for comparison
        cursor = db.execute("""
            SELECT 
                COUNT(*) as count,
                COALESCE(SUM(net_weight), 0) as total_weight,
                COALESCE(SUM(final_money), 0) as total_money
            FROM weighing_records 
            WHERE DATE(created_at, 'localtime') = DATE('now', 'localtime')
            AND status IN ('completed', 'printed')
        """)
        today_stats = dict(cursor.fetchone())
        
        # This week stats
        cursor = db.execute("""
            SELECT 
                COUNT(*) as count,
                COALESCE(SUM(net_weight), 0) as total_weight,
                COALESCE(SUM(final_money), 0) as total_money
            FROM weighing_records 
            WHERE DATE(created_at, 'localtime') >= DATE('now', '-7 days', 'localtime')
            AND status IN ('completed', 'printed')
        """)
        week_stats = dict(cursor.fetchone())
        
        # This month stats
        cursor = db.execute("""
            SELECT 
                COUNT(*) as count,
                COALESCE(SUM(net_weight), 0) as total_weight,
                COALESCE(SUM(final_money), 0) as total_money
            FROM weighing_records 
            WHERE strftime('%Y-%m', created_at, 'localtime') = strftime('%Y-%m', 'now', 'localtime')
            AND status IN ('completed', 'printed')
        """)
        month_stats = dict(cursor.fetchone())
        
        # Active farmers today
        cursor = db.execute("""
            SELECT COUNT(DISTINCT farmer_id) as count
            FROM weighing_records 
            WHERE DATE(created_at, 'localtime') = DATE('now', 'localtime')
            AND farmer_id IS NOT NULL
        """)
        active_farmers = cursor.fetchone()['count']
        
        # Pending weighings (รอชั่งออก)
        cursor = db.execute("""
            SELECT COUNT(*) as count
            FROM weighing_records 
            WHERE status = 'weighing'
        """)
        pending = cursor.fetchone()['count']
        
        return {
            "today": {
                "records": today_stats['count'],
                "weight_kg": round(today_stats['total_weight'], 2),
                "money_baht": round(today_stats['total_money'], 2),
                "farmers": active_farmers,
                "pending": pending
            },
            "week": {
                "records": week_stats['count'],
                "weight_kg": round(week_stats['total_weight'], 2),
                "money_baht": round(week_stats['total_money'], 2)
            },
            "month": {
                "records": month_stats['count'],
                "weight_kg": round(month_stats['total_weight'], 2),
                "money_baht": round(month_stats['total_money'], 2)
            },
            "generated_at": datetime.now().isoformat()
        }
        
    except Exception as e:
        logging.error(f"Dashboard stats error: {e}")
        return {"error": str(e)}


@router.get("/dashboard/charts/daily")
async def get_daily_chart_data(
    days: int = Query(7, ge=1, le=30),
    db: sqlite3.Connection = Depends(get_db)
):
    """
    Get daily weighing trend for chart
    ข้อมูลแนวโน้มรายวัน 7 วัน
    """
    try:
        cursor = db.execute(f"""
            WITH RECURSIVE dates(d) AS (
                SELECT DATE('now', '-{days-1} days', 'localtime')
                UNION ALL
                SELECT DATE(d, '+1 day') FROM dates WHERE d < DATE('now', 'localtime')
            )
            SELECT 
                dates.d as date,
                COALESCE(COUNT(wr.id), 0) as records,
                COALESCE(SUM(wr.net_weight), 0) as weight
            FROM dates
            LEFT JOIN weighing_records wr 
                ON DATE(wr.created_at, 'localtime') = dates.d 
                AND wr.status IN ('completed', 'printed')
            GROUP BY dates.d
            ORDER BY dates.d
        """)
        
        rows = cursor.fetchall()
        
        return {
            "labels": [row['date'] for row in rows],
            "records": [row['records'] for row in rows],
            "weights": [round(row['weight'], 2) for row in rows]
        }
        
    except Exception as e:
        logging.error(f"Daily chart error: {e}")
        return {"labels": [], "records": [], "weights": []}


@router.get("/dashboard/charts/hourly")
async def get_hourly_chart_data(db: sqlite3.Connection = Depends(get_db)):
    """
    Get hourly distribution for today
    การกระจายตามชั่วโมงของวันนี้
    """
    try:
        cursor = db.execute("""
            WITH hours AS (
                SELECT 6 as h UNION SELECT 7 UNION SELECT 8 UNION SELECT 9 
                UNION SELECT 10 UNION SELECT 11 UNION SELECT 12 UNION SELECT 13 
                UNION SELECT 14 UNION SELECT 15 UNION SELECT 16 UNION SELECT 17 
                UNION SELECT 18 UNION SELECT 19 UNION SELECT 20
            )
            SELECT 
                hours.h as hour,
                COALESCE(COUNT(wr.id), 0) as records,
                COALESCE(SUM(wr.net_weight), 0) as weight
            FROM hours
            LEFT JOIN weighing_records wr 
                ON CAST(strftime('%H', wr.created_at, 'localtime') AS INTEGER) = hours.h
                AND DATE(wr.created_at, 'localtime') = DATE('now', 'localtime')
                AND wr.status IN ('completed', 'printed')
            GROUP BY hours.h
            ORDER BY hours.h
        """)
        
        rows = cursor.fetchall()
        
        return {
            "labels": [f"{row['hour']:02d}:00" for row in rows],
            "records": [row['records'] for row in rows],
            "weights": [round(row['weight'], 2) for row in rows]
        }
        
    except Exception as e:
        logging.error(f"Hourly chart error: {e}")
        return {"labels": [], "records": [], "weights": []}


@router.get("/dashboard/top-farmers")
async def get_top_farmers(
    limit: int = Query(5, ge=1, le=20),
    period: str = Query("month", regex="^(today|week|month|all)$"),
    db: sqlite3.Connection = Depends(get_db)
):
    """
    Get top farmers by weight
    ชาวไร่ที่ส่งอ้อยมากที่สุด
    """
    try:
        date_filter = ""
        if period == "today":
            date_filter = "AND DATE(wr.created_at, 'localtime') = DATE('now', 'localtime')"
        elif period == "week":
            date_filter = "AND DATE(wr.created_at, 'localtime') >= DATE('now', '-7 days', 'localtime')"
        elif period == "month":
            date_filter = "AND strftime('%Y-%m', wr.created_at, 'localtime') = strftime('%Y-%m', 'now', 'localtime')"
        
        cursor = db.execute(f"""
            SELECT 
                COALESCE(wr.farmer_name, 'ไม่ระบุ') as name,
                COUNT(*) as records,
                SUM(wr.net_weight) as total_weight,
                SUM(wr.final_money) as total_money
            FROM weighing_records wr
            WHERE wr.status IN ('completed', 'printed')
            {date_filter}
            GROUP BY wr.farmer_id, wr.farmer_name
            ORDER BY total_weight DESC
            LIMIT ?
        """, (limit,))
        
        rows = cursor.fetchall()
        
        return {
            "farmers": [
                {
                    "name": row['name'],
                    "records": row['records'],
                    "weight_kg": round(row['total_weight'] or 0, 2),
                    "money_baht": round(row['total_money'] or 0, 2)
                }
                for row in rows
            ],
            "period": period
        }
        
    except Exception as e:
        logging.error(f"Top farmers error: {e}")
        return {"farmers": [], "period": period}


@router.get("/dashboard/recent")
async def get_recent_records(
    limit: int = Query(10, ge=1, le=50),
    db: sqlite3.Connection = Depends(get_db)
):
    """
    Get recent weighing records
    รายการชั่งล่าสุด
    """
    try:
        cursor = db.execute("""
            SELECT 
                ticket_no,
                license_plate,
                farmer_name,
                net_weight,
                status,
                strftime('%H:%M', created_at, 'localtime') as time,
                strftime('%d/%m', created_at, 'localtime') as date
            FROM weighing_records
            ORDER BY created_at DESC
            LIMIT ?
        """, (limit,))
        
        rows = cursor.fetchall()
        
        return {
            "records": [
                {
                    "ticket_no": row['ticket_no'] or '-',
                    "plate": row['license_plate'],
                    "farmer": row['farmer_name'] or 'ไม่ระบุ',
                    "weight_kg": round(row['net_weight'] or 0, 2),
                    "status": row['status'],
                    "time": row['time'],
                    "date": row['date']
                }
                for row in rows
            ]
        }
        
    except Exception as e:
        logging.error(f"Recent records error: {e}")
        return {"records": []}


@router.get("/dashboard/status-breakdown")
async def get_status_breakdown(db: sqlite3.Connection = Depends(get_db)):
    """
    Get status breakdown for donut chart
    สถานะรายการวันนี้
    """
    try:
        cursor = db.execute("""
            SELECT 
                status,
                COUNT(*) as count
            FROM weighing_records
            WHERE DATE(created_at, 'localtime') = DATE('now', 'localtime')
            GROUP BY status
        """)
        
        rows = cursor.fetchall()
        status_map = {
            'pending': 'รอดำเนินการ',
            'weighing': 'กำลังชั่ง',
            'completed': 'เสร็จสิ้น',
            'printed': 'พิมพ์แล้ว'
        }
        
        return {
            "labels": [status_map.get(row['status'], row['status']) for row in rows],
            "values": [row['count'] for row in rows],
            "colors": ['#ffa500', '#00bcd4', '#4caf50', '#9c27b0']
        }
        
    except Exception as e:
        logging.error(f"Status breakdown error: {e}")
        return {"labels": [], "values": [], "colors": []}
