# api/weighing_endpoints.py
from fastapi import APIRouter, HTTPException, Depends, Query
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import sqlite3
import uuid
import logging

router = APIRouter()

class WeighingRecordResponse(BaseModel):
    id: int
    record_uuid: str
    license_plate: str
    farmer_id: Optional[int]
    farmer_name: Optional[str]
    first_weight: Optional[float]
    second_weight: Optional[float]
    net_weight: Optional[float]
    first_weight_time: Optional[datetime]
    second_weight_time: Optional[datetime]
    status: str
    created_at: datetime

class WeighingRecordCreate(BaseModel):
    license_plate: str
    farmer_id: Optional[int] = None
    first_weight: float
    second_weight: Optional[float] = None

class WeighingRecordUpdate(BaseModel):
    second_weight: Optional[float] = None
    net_weight: Optional[float] = None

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

@router.post("/weighing", response_model=WeighingRecordResponse)
async def create_weighing_record(
    record: WeighingRecordCreate,
    db: sqlite3.Connection = Depends(get_db)
):
    """Create a new weighing record"""
    try:
        record_uuid = str(uuid.uuid4())
        
        # Check if this is second weighing for existing record
        if record.second_weight is None:
            cursor = db.execute("""
                SELECT id, first_weight FROM weighing_records
                WHERE license_plate = ? AND second_weight IS NULL
                ORDER BY created_at DESC LIMIT 1
            """, (record.license_plate,))
            existing = cursor.fetchone()
            
            if existing:
                # This is second weighing
                net_weight = abs(existing['first_weight'] - record.first_weight)
                db.execute("""
                    UPDATE weighing_records
                    SET second_weight = ?, net_weight = ?, 
                        second_weight_time = ?, status = 'completed'
                    WHERE id = ?
                """, (record.first_weight, net_weight, datetime.now(), existing['id']))
                db.commit()
                
                cursor = db.execute("SELECT * FROM weighing_records WHERE id = ?", (existing['id'],))
                row = cursor.fetchone()
                return dict(row)
        
        # Create new record (first weighing)
        cursor = db.execute("""
            INSERT INTO weighing_records (
                record_uuid, license_plate, farmer_id, farmer_name,
                first_weight, first_weight_time, status
            ) VALUES (?, ?, ?, 
                (SELECT name FROM farmers WHERE id = ?), ?, ?, 'pending')
        """, (
            record_uuid, record.license_plate, record.farmer_id,
            record.farmer_id, record.first_weight, datetime.now()
        ))
        db.commit()
        
        cursor = db.execute("SELECT * FROM weighing_records WHERE id = ?", (cursor.lastrowid,))
        row = cursor.fetchone()
        return dict(row)
        
    except Exception as e:
        logging.error(f"Error creating weighing record: {e}")
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/weighing/pending")
async def get_pending_weighing_records(
    db: sqlite3.Connection = Depends(get_db)
):
    """
    Get all pending weighing records (trucks waiting for weigh-out)
    รายการรถที่ชั่งเข้าแล้วรอชั่งออก
    """
    try:
        query = """
            SELECT 
                id, ticket_no, license_plate, farmer_name,
                first_weight, 
                strftime('%H:%M', first_weight_time) as weigh_in_time,
                strftime('%d/%m/%Y', created_at) as date,
                created_at
            FROM weighing_records 
            WHERE status = 'weighing'
            ORDER BY created_at ASC
        """
        cursor = db.execute(query)
        rows = cursor.fetchall()
        
        records = []
        for row in rows:
            records.append({
                "id": row["id"],
                "ticket_no": row["ticket_no"],
                "license_plate": row["license_plate"],
                "farmer_name": row["farmer_name"] or "ไม่ระบุ",
                "first_weight": row["first_weight"],
                "weigh_in_time": row["weigh_in_time"],
                "date": row["date"],
                "created_at": row["created_at"]
            })
        
        return {
            "success": True,
            "count": len(records),
            "records": records
        }
        
    except Exception as e:
        logging.error(f"Error getting pending records: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/weighing/{record_id}", response_model=WeighingRecordResponse)
async def get_weighing_record(
    record_id: int,
    db: sqlite3.Connection = Depends(get_db)
):
    """Get a specific weighing record"""
    cursor = db.execute("SELECT * FROM weighing_records WHERE id = ?", (record_id,))
    row = cursor.fetchone()
    
    if not row:
        raise HTTPException(status_code=404, detail="Record not found")
    
    return dict(row)

@router.get("/weighing", response_model=List[WeighingRecordResponse])
async def list_weighing_records(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    status: Optional[str] = None,
    license_plate: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    db: sqlite3.Connection = Depends(get_db)
):
    """List weighing records with filtering"""
    query = "SELECT * FROM weighing_records WHERE 1=1"
    params = []
    
    if status:
        query += " AND status = ?"
        params.append(status)
    
    if license_plate:
        query += " AND license_plate LIKE ?"
        params.append(f"%{license_plate}%")
    
    if start_date:
        query += " AND created_at >= ?"
        params.append(start_date)
    
    if end_date:
        query += " AND created_at <= ?"
        params.append(end_date)
    
    query += " ORDER BY created_at DESC LIMIT ? OFFSET ?"
    params.extend([limit, skip])
    
    cursor = db.execute(query, params)
    rows = cursor.fetchall()
    
    return [dict(row) for row in rows]

@router.get("/weighing/list")
async def list_weighing_records_filtered(
    date: Optional[str] = Query(None, description="Date in YYYY-MM-DD format"),
    year: Optional[int] = Query(None, ge=2020, le=2100),
    month: Optional[int] = Query(None, ge=1, le=12),
    limit: int = Query(500, ge=1, le=1000),
    db: sqlite3.Connection = Depends(get_db)
):
    """
    List weighing records with date filtering for Reports
    รายการชั่งพร้อม filter ตามวันที่/เดือน
    """
    try:
        query = """
            SELECT 
                wr.id, wr.ticket_no, wr.license_plate, wr.farmer_name,
                wr.first_weight, wr.second_weight, wr.net_weight,
                wr.final_money, wr.status,
                datetime(wr.created_at, 'localtime') as created_at,
                strftime('%d/%m/%Y', wr.created_at, 'localtime') as date,
                strftime('%H:%M', wr.created_at, 'localtime') as time
            FROM weighing_records wr
            WHERE 1=1
        """
        params = []
        
        # Handle date filter - clean empty string
        if date and date.strip():
            query += " AND DATE(wr.created_at, 'localtime') = DATE(?)"
            params.append(date.strip())
        elif year and month:
            query += " AND strftime('%Y', wr.created_at, 'localtime') = ? AND strftime('%m', wr.created_at, 'localtime') = ?"
            params.append(str(year))
            params.append(f"{month:02d}")
        elif year:
            query += " AND strftime('%Y', wr.created_at, 'localtime') = ?"
            params.append(str(year))
        
        query += " ORDER BY wr.created_at DESC LIMIT ?"
        params.append(limit)

        
        cursor = db.execute(query, params)
        rows = cursor.fetchall()
        
        records = []
        for row in rows:
            records.append({
                "id": row["id"],
                "ticket_no": row["ticket_no"],
                "plate": row["license_plate"],
                "license_plate": row["license_plate"],
                "farmer": row["farmer_name"],
                "farmer_name": row["farmer_name"],
                "first_weight": row["first_weight"] or 0,
                "second_weight": row["second_weight"] or 0,
                "net_weight": row["net_weight"] or 0,
                "weight_kg": row["net_weight"] or 0,
                "final_money": row["final_money"] or 0,
                "status": row["status"],
                "created_at": row["created_at"],
                "date": row["date"],
                "time": row["time"]
            })
        
        return {"records": records}
        
    except Exception as e:
        logging.error(f"List weighing error: {e}")
        return {"records": [], "error": str(e)}

@router.get("/weighing/export/csv")
async def export_weighing_csv(
    date: Optional[str] = Query(None, description="Date in YYYY-MM-DD format"),
    year: Optional[int] = Query(None, ge=2020, le=2100),
    month: Optional[int] = Query(None, ge=1, le=12),
    db: sqlite3.Connection = Depends(get_db)
):
    """
    Export weighing records to CSV
    ส่งออกข้อมูลการชั่งเป็นไฟล์ CSV
    """
    from fastapi.responses import StreamingResponse
    import io
    import csv
    
    try:
        query = """
            SELECT 
                wr.ticket_no as 'เลขที่ใบชั่ง',
                strftime('%d/%m/%Y', wr.created_at, 'localtime') as 'วันที่',
                strftime('%H:%M', wr.created_at, 'localtime') as 'เวลา',
                wr.license_plate as 'ทะเบียนรถ',
                wr.farmer_name as 'ชื่อชาวไร่',
                wr.first_weight as 'น้ำหนักชั่งเข้า (kg)',
                wr.second_weight as 'น้ำหนักชั่งออก (kg)',
                wr.net_weight as 'น้ำหนักสุทธิ (kg)',
                wr.price_per_kg as 'ราคา/kg',
                wr.final_money as 'ยอดเงิน (บาท)',
                wr.status as 'สถานะ'
            FROM weighing_records wr
            WHERE 1=1
        """
        params = []
        
        # Handle date filter - clean empty string
        if date and date.strip():
            query += " AND DATE(wr.created_at, 'localtime') = DATE(?)"
            params.append(date.strip())
        elif year and month:
            query += " AND strftime('%Y', wr.created_at, 'localtime') = ? AND strftime('%m', wr.created_at, 'localtime') = ?"
            params.append(str(year))
            params.append(f"{month:02d}")
        elif year:
            query += " AND strftime('%Y', wr.created_at, 'localtime') = ?"
            params.append(str(year))
        
        query += " ORDER BY wr.created_at DESC"
        
        cursor = db.execute(query, params)
        rows = cursor.fetchall()
        columns = [description[0] for description in cursor.description]
        
        # Create CSV in memory
        output = io.StringIO()
        # Add BOM for Thai character support in Excel
        output.write('\ufeff')
        
        writer = csv.writer(output)
        writer.writerow(columns)
        
        for row in rows:
            writer.writerow(row)
        
        output.seek(0)
        
        # Generate filename
        if date:
            filename = f"weighing_report_{date}.csv"
        elif year and month:
            filename = f"weighing_report_{year}_{month:02d}.csv"
        else:
            filename = f"weighing_report_all.csv"
        
        return StreamingResponse(
            iter([output.getvalue()]),
            media_type="text/csv",
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )
        
    except Exception as e:
        logging.error(f"CSV export error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/weighing/{record_id}", response_model=WeighingRecordResponse)
async def update_weighing_record(
    record_id: int,
    update: WeighingRecordUpdate,
    db: sqlite3.Connection = Depends(get_db)
):
    """Update a weighing record"""
    try:
        cursor = db.execute("SELECT * FROM weighing_records WHERE id = ?", (record_id,))
        existing = cursor.fetchone()
        
        if not existing:
            raise HTTPException(status_code=404, detail="Record not found")
        
        updates = []
        params = []
        
        if update.second_weight is not None:
            updates.append("second_weight = ?")
            params.append(update.second_weight)
            updates.append("second_weight_time = ?")
            params.append(datetime.now())
            
            # Calculate net weight if both weights available
            if existing['first_weight'] is not None:
                net_weight = abs(existing['first_weight'] - update.second_weight)
                updates.append("net_weight = ?")
                params.append(net_weight)
                updates.append("status = 'completed'")
        
        if update.net_weight is not None:
            updates.append("net_weight = ?")
            params.append(update.net_weight)
        
        if not updates:
            raise HTTPException(status_code=400, detail="No fields to update")
        
        params.append(record_id)
        query = f"UPDATE weighing_records SET {', '.join(updates)} WHERE id = ?"
        db.execute(query, params)
        db.commit()
        
        cursor = db.execute("SELECT * FROM weighing_records WHERE id = ?", (record_id,))
        row = cursor.fetchone()
        return dict(row)
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error updating weighing record: {e}")
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/weighing/{record_id}")
async def delete_weighing_record(
    record_id: int,
    db: sqlite3.Connection = Depends(get_db)
):
    """Delete a weighing record (requires admin permission)"""
    try:
        cursor = db.execute("SELECT * FROM weighing_records WHERE id = ?", (record_id,))
        if not cursor.fetchone():
            raise HTTPException(status_code=404, detail="Record not found")
        
        db.execute("DELETE FROM weighing_records WHERE id = ?", (record_id,))
        db.commit()
        
        return {"status": "success", "message": "Record deleted"}
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error deleting weighing record: {e}")
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/weighing/stats/summary")
async def get_weighing_stats(
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    db: sqlite3.Connection = Depends(get_db)
):
    """Get weighing statistics summary"""
    query = """
        SELECT 
            COUNT(*) as total_records,
            SUM(net_weight) as total_weight,
            AVG(net_weight) as avg_weight,
            COUNT(DISTINCT license_plate) as unique_vehicles,
            COUNT(DISTINCT farmer_id) as unique_farmers
        FROM weighing_records
        WHERE status = 'completed'
    """
    params = []
    
    if start_date:
        query += " AND created_at >= ?"
        params.append(start_date)
    
    if end_date:
        query += " AND created_at <= ?"
        params.append(end_date)
    
    cursor = db.execute(query, params)
    row = cursor.fetchone()
    
    return {
        "total_records": row[0] or 0,
        "total_weight_kg": row[1] or 0,
        "avg_weight_kg": row[2] or 0,
        "unique_vehicles": row[3] or 0,
        "unique_farmers": row[4] or 0
    }


# =========================================
# WEIGH-IN / WEIGH-OUT ENDPOINTS
# =========================================

class WeighInRequest(BaseModel):
    license_plate: str
    farmer_id: Optional[int] = None
    farmer_name: Optional[str] = None
    first_weight: float

class WeighOutRequest(BaseModel):
    ticket_no: str
    second_weight: float

class PrintRequest(BaseModel):
    ticket_no: str

@router.post("/weighing/weigh-in")
async def weigh_in(
    request: WeighInRequest,
    db: sqlite3.Connection = Depends(get_db)
):
    """ชั่งเข้า - บันทึกน้ำหนักครั้งที่ 1"""
    try:
        record_uuid = str(uuid.uuid4())
        
        # Generate ticket number
        cursor = db.execute("SELECT value FROM settings WHERE key = 'last_ticket_no'")
        row = cursor.fetchone()
        last_no = int(row['value']) if row else 0
        ticket_no = str(last_no + 1).zfill(6)
        
        # Update last ticket number
        db.execute("INSERT OR REPLACE INTO settings (key, value) VALUES ('last_ticket_no', ?)", (str(last_no + 1),))
        
        # Insert weighing record
        cursor = db.execute("""
            INSERT INTO weighing_records (
                record_uuid, ticket_no, license_plate, farmer_id, farmer_name,
                first_weight, first_weight_time, status
            ) VALUES (?, ?, ?, ?, ?, ?, datetime('now', 'localtime'), 'weighing')
        """, (record_uuid, ticket_no, request.license_plate, request.farmer_id, 
              request.farmer_name, request.first_weight))
        db.commit()
        
        return {
            "success": True,
            "ticket_no": ticket_no,
            "record_uuid": record_uuid,
            "first_weight": request.first_weight
        }
        
    except Exception as e:
        logging.error(f"Weigh-in error: {e}")
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/weighing/weigh-out")
async def weigh_out(
    request: WeighOutRequest,
    db: sqlite3.Connection = Depends(get_db)
):
    """ชั่งออก - บันทึกน้ำหนักครั้งที่ 2 และคำนวณน้ำหนักสุทธิ"""
    try:
        # Find existing record by ticket_no
        cursor = db.execute("""
            SELECT id, first_weight FROM weighing_records 
            WHERE ticket_no = ? AND status = 'weighing'
        """, (request.ticket_no,))
        record = cursor.fetchone()
        
        if not record:
            raise HTTPException(status_code=404, detail="ไม่พบรายการชั่งเข้า")
        
        net_weight = abs(record['first_weight'] - request.second_weight)
        
        # Update record
        db.execute("""
            UPDATE weighing_records 
            SET second_weight = ?, net_weight = ?, 
                second_weight_time = datetime('now', 'localtime'), status = 'completed'
            WHERE id = ?
        """, (request.second_weight, net_weight, record['id']))
        db.commit()
        
        return {
            "success": True,
            "ticket_no": request.ticket_no,
            "first_weight": record['first_weight'],
            "second_weight": request.second_weight,
            "net_weight": net_weight
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Weigh-out error: {e}")
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/weighing/print")
async def print_weighing_receipt(
    request: PrintRequest,
    db: sqlite3.Connection = Depends(get_db)
):
    """พิมพ์ใบเสร็จสำหรับรายการที่เสร็จแล้ว"""
    import subprocess
    import os
    
    try:
        # Get record data
        cursor = db.execute("""
            SELECT * FROM weighing_records WHERE ticket_no = ?
        """, (request.ticket_no,))
        record = cursor.fetchone()
        
        if not record:
            raise HTTPException(status_code=404, detail="ไม่พบรายการ")
        
        # Run print script
        script_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'epson_thai_print.py')
        result = subprocess.run(
            ['python3', script_path],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            # Update status to printed
            db.execute("UPDATE weighing_records SET status = 'printed' WHERE ticket_no = ?", (request.ticket_no,))
            db.commit()
            
            return {"success": True, "message": "พิมพ์สำเร็จ"}
        else:
            raise Exception(result.stderr or "Print failed")
            
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Print error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/test-print")
async def test_print_receipt():
    """
    Test print a sample receipt by running epson_thai_print.py directly
    ทดสอบพิมพ์ใบเสร็จตัวอย่างโดยเรียกไฟล์ epson_thai_print.py โดยตรง
    ไม่ต้องเชื่อมต่อฐานข้อมูล - ใช้ข้อมูลตัวอย่างที่อยู่ในไฟล์
    """
    import subprocess
    from pathlib import Path
    
    try:
        # Path to epson_thai_print.py
        script_path = Path(__file__).parent.parent / "epson_thai_print.py"
        
        if not script_path.exists():
            raise HTTPException(status_code=404, detail=f"ไม่พบไฟล์ {script_path}")
        
        logging.info(f"🖨️ Running test print: {script_path}")
        
        # Run the script directly using subprocess
        result = subprocess.run(
            ["python3", str(script_path)],
            capture_output=True,
            text=True,
            timeout=30,
            cwd=str(script_path.parent)  # Run from script's directory
        )
        
        # Check result
        if result.returncode == 0:
            return {
                "status": "success",
                "message": "ทดสอบพิมพ์ใบเสร็จสำเร็จ",
                "output": result.stdout,
                "printed": True
            }
        else:
            logging.warning(f"Print script output: {result.stderr}")
            return {
                "status": "partial",
                "message": "สร้างใบเสร็จแล้ว (อาจไม่มีเครื่องพิมพ์เชื่อมต่อ)",
                "output": result.stdout,
                "error": result.stderr,
                "printed": False
            }
            
    except subprocess.TimeoutExpired:
        logging.error("Print script timed out")
        raise HTTPException(status_code=504, detail="การพิมพ์ใช้เวลานานเกินไป")
    except Exception as e:
        logging.error(f"Error in test print: {e}")
        raise HTTPException(status_code=500, detail=f"เกิดข้อผิดพลาด: {str(e)}")

