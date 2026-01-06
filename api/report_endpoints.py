# api/report_endpoints.py
from fastapi import APIRouter, HTTPException, Depends, Query
from pydantic import BaseModel
from typing import Optional
from datetime import datetime, date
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

def get_report_generator():
    """Report generator dependency"""
    from reports.report_generator import ReportGenerator
    db = get_db()
    return ReportGenerator(db)

@router.get("/reports/daily")
async def get_daily_report(
    report_date: date = Query(..., description="Date for daily report (YYYY-MM-DD)"),
    db: sqlite3.Connection = Depends(get_db)
):
    """Generate daily weighing report"""
    try:
        from reports.report_generator import ReportGenerator
        generator = ReportGenerator(db)
        
        report_datetime = datetime.combine(report_date, datetime.min.time())
        report = await generator.generate_daily_report(report_datetime)
        
        return report
        
    except Exception as e:
        logging.error(f"Error generating daily report: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/reports/monthly")
async def get_monthly_report(
    year: int = Query(..., ge=2020, le=2100),
    month: int = Query(..., ge=1, le=12),
    db: sqlite3.Connection = Depends(get_db)
):
    """Generate monthly weighing report"""
    try:
        from reports.report_generator import ReportGenerator
        generator = ReportGenerator(db)
        
        report = await generator.generate_monthly_report(year, month)
        
        return report
        
    except Exception as e:
        logging.error(f"Error generating monthly report: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/reports/farmer/{farmer_id}")
async def get_farmer_report(
    farmer_id: int,
    start_date: datetime = Query(..., description="Start date (ISO format)"),
    end_date: datetime = Query(..., description="End date (ISO format)"),
    db: sqlite3.Connection = Depends(get_db)
):
    """Generate report for specific farmer"""
    try:
        from reports.report_generator import ReportGenerator
        generator = ReportGenerator(db)
        
        report = await generator.generate_farmer_report(farmer_id, start_date, end_date)
        
        if not report:
            raise HTTPException(status_code=404, detail="Farmer not found or no records")
        
        return report
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error generating farmer report: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/reports/export/csv")
async def export_report_csv(
    report_type: str = Query(..., regex="^(daily|monthly|farmer)$"),
    report_date: Optional[date] = None,
    year: Optional[int] = None,
    month: Optional[int] = None,
    farmer_id: Optional[int] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    db: sqlite3.Connection = Depends(get_db)
):
    """Export report to CSV"""
    try:
        from reports.report_generator import ReportGenerator
        from fastapi.responses import FileResponse
        import os
        
        generator = ReportGenerator(db)
        
        if report_type == 'daily' and report_date:
            report_datetime = datetime.combine(report_date, datetime.min.time())
            report_data = await generator.generate_daily_report(report_datetime)
            filename = await generator.export_to_csv(report_data, 'daily')
            
        elif report_type == 'monthly' and year and month:
            report_data = await generator.generate_monthly_report(year, month)
            filename = await generator.export_to_csv(report_data, 'monthly')
            
        elif report_type == 'farmer' and farmer_id and start_date and end_date:
            report_data = await generator.generate_farmer_report(farmer_id, start_date, end_date)
            if not report_data:
                raise HTTPException(status_code=404, detail="No data found")
            filename = await generator.export_to_csv(report_data, 'farmer')
            
        else:
            raise HTTPException(status_code=400, detail="Missing required parameters")
        
        if os.path.exists(filename):
            return FileResponse(
                filename,
                media_type='text/csv',
                filename=os.path.basename(filename)
            )
        else:
            raise HTTPException(status_code=500, detail="File generation failed")
            
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error exporting report: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/reports/chart")
async def get_report_chart(
    chart_type: str = Query(..., regex="^(hourly_distribution|daily_trend)$"),
    report_date: Optional[date] = None,
    year: Optional[int] = None,
    month: Optional[int] = None,
    db: sqlite3.Connection = Depends(get_db)
):
    """Generate chart image for report"""
    try:
        from reports.report_generator import ReportGenerator
        
        generator = ReportGenerator(db)
        data = []
        
        if chart_type == 'hourly_distribution' and report_date:
            report_datetime = datetime.combine(report_date, datetime.min.time())
            report_data = await generator.generate_daily_report(report_datetime)
            data = report_data.get('hourly_distribution', [])
            
        elif chart_type == 'daily_trend' and year and month:
            report_data = await generator.generate_monthly_report(year, month)
            data = report_data.get('daily_data', [])
            
        else:
            raise HTTPException(status_code=400, detail="Missing required parameters")
        
        chart_base64 = await generator.generate_chart(data, chart_type)
        
        from fastapi.responses import Response
        import base64
        
        # Decode base64 and return as image
        image_data = base64.b64decode(chart_base64.split(',')[1])
        return Response(content=image_data, media_type='image/png')
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error generating chart: {e}")
        raise HTTPException(status_code=500, detail=str(e))

