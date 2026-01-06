# api/farmer_endpoints.py
from fastapi import APIRouter, HTTPException, Depends, Query
from pydantic import BaseModel
from typing import Optional, List
import sqlite3
import logging

router = APIRouter()

class FarmerResponse(BaseModel):
    id: int
    name: str
    phone: Optional[str]
    line_id: Optional[str]
    address: Optional[str]
    sync_timestamp: Optional[str]

class FarmerCreate(BaseModel):
    name: str
    phone: Optional[str] = None
    line_id: Optional[str] = None
    address: Optional[str] = None
    license_plate: Optional[str] = None  # ทะเบียนรถ

class FarmerUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    line_id: Optional[str] = None
    address: Optional[str] = None

def get_db():
    """Database dependency - creates new connection per request"""
    from config.config_manager import ConfigurationManager
    config = ConfigurationManager()
    db_path = config.get('database.local_db_path', 'data/local.db')
    # check_same_thread=False allows connection to be used across threads (required for FastAPI async)
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

@router.get("/farmers", response_model=List[FarmerResponse])
async def list_farmers(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    search: Optional[str] = None,
    db: sqlite3.Connection = Depends(get_db)
):
    """List all farmers with optional search"""
    query = "SELECT * FROM farmers WHERE 1=1"
    params = []
    
    if search:
        query += " AND (name LIKE ? OR phone LIKE ?)"
        params.extend([f"%{search}%", f"%{search}%"])
    
    query += " ORDER BY name LIMIT ? OFFSET ?"
    params.extend([limit, skip])
    
    cursor = db.execute(query, params)
    rows = cursor.fetchall()
    
    return [dict(row) for row in rows]

@router.get("/farmers/{farmer_id}", response_model=FarmerResponse)
async def get_farmer(
    farmer_id: int,
    db: sqlite3.Connection = Depends(get_db)
):
    """Get a specific farmer by ID"""
    cursor = db.execute("SELECT * FROM farmers WHERE id = ?", (farmer_id,))
    row = cursor.fetchone()
    
    if not row:
        raise HTTPException(status_code=404, detail="Farmer not found")
    
    return dict(row)

@router.get("/farmers/by-plate/{license_plate}")
async def get_farmer_by_plate(
    license_plate: str,
    db: sqlite3.Connection = Depends(get_db)
):
    """
    Get farmer information by license plate
    ค้นหาข้อมูลชาวไร่จากเลขทะเบียนรถ
    """
    # Normalize plate (remove spaces, dashes)
    normalized_plate = license_plate.replace(" ", "").replace("-", "").strip().upper()
    search_patterns = [
        license_plate,
        normalized_plate,
        f"%{license_plate}%",
        f"%{normalized_plate}%"
    ]
    
    # Try searching in farmer_vehicles table first
    cursor = db.execute("""
        SELECT f.* FROM farmers f
        JOIN farmer_vehicles fv ON fv.farmer_id = f.id
        WHERE fv.license_plate = ? 
           OR REPLACE(REPLACE(fv.license_plate, ' ', ''), '-', '') = ?
        LIMIT 1
    """, (license_plate, normalized_plate))
    
    row = cursor.fetchone()
    
    # If not found, try searching in farmers.license_plates column
    if not row:
        cursor = db.execute("""
            SELECT * FROM farmers
            WHERE license_plates LIKE ?
               OR license_plates LIKE ?
               OR REPLACE(REPLACE(license_plates, ' ', ''), '-', '') LIKE ?
            LIMIT 1
        """, (f"%{license_plate}%", f"%{normalized_plate}%", f"%{normalized_plate}%"))
        row = cursor.fetchone()
    
    if row:
        result = dict(row)
        result['license_plate'] = license_plate  # Add plate for display
        return result
    
    return None

@router.post("/farmers", response_model=FarmerResponse)
async def create_farmer(
    farmer: FarmerCreate,
    db: sqlite3.Connection = Depends(get_db)
):
    """
    Create a new farmer record
    ลงทะเบียนชาวไร่ใหม่ พร้อมเลขทะเบียนรถ
    """
    try:
        # Insert into farmers table
        cursor = db.execute("""
            INSERT INTO farmers (name, phone, line_id, address, license_plates, sync_timestamp)
            VALUES (?, ?, ?, ?, ?, datetime('now', 'localtime'))
        """, (farmer.name, farmer.phone, farmer.line_id, farmer.address, farmer.license_plate))
        farmer_id = cursor.lastrowid
        
        # Also add to farmer_vehicles if plate provided
        if farmer.license_plate:
            db.execute("""
                INSERT OR IGNORE INTO farmer_vehicles (farmer_id, license_plate, is_primary)
                VALUES (?, ?, 1)
            """, (farmer_id, farmer.license_plate))
        
        db.commit()
        
        cursor = db.execute("SELECT * FROM farmers WHERE id = ?", (farmer_id,))
        row = cursor.fetchone()
        return dict(row)
        
    except Exception as e:
        logging.error(f"Error creating farmer: {e}")
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/farmers/{farmer_id}", response_model=FarmerResponse)
async def update_farmer(
    farmer_id: int,
    farmer: FarmerUpdate,
    db: sqlite3.Connection = Depends(get_db)
):
    """Update farmer information"""
    try:
        cursor = db.execute("SELECT * FROM farmers WHERE id = ?", (farmer_id,))
        if not cursor.fetchone():
            raise HTTPException(status_code=404, detail="Farmer not found")
        
        updates = []
        params = []
        
        if farmer.name is not None:
            updates.append("name = ?")
            params.append(farmer.name)
        
        if farmer.phone is not None:
            updates.append("phone = ?")
            params.append(farmer.phone)
        
        if farmer.line_id is not None:
            updates.append("line_id = ?")
            params.append(farmer.line_id)
        
        if farmer.address is not None:
            updates.append("address = ?")
            params.append(farmer.address)
        
        if not updates:
            raise HTTPException(status_code=400, detail="No fields to update")
        
        updates.append("sync_timestamp = datetime('now', 'localtime')")
        params.append(farmer_id)
        
        query = f"UPDATE farmers SET {', '.join(updates)} WHERE id = ?"
        db.execute(query, params)
        db.commit()
        
        cursor = db.execute("SELECT * FROM farmers WHERE id = ?", (farmer_id,))
        row = cursor.fetchone()
        return dict(row)
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error updating farmer: {e}")
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/farmers/{farmer_id}/weighing-history")
async def get_farmer_weighing_history(
    farmer_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=500),
    db: sqlite3.Connection = Depends(get_db)
):
    """Get weighing history for a specific farmer"""
    cursor = db.execute("SELECT * FROM farmers WHERE id = ?", (farmer_id,))
    farmer = cursor.fetchone()
    
    if not farmer:
        raise HTTPException(status_code=404, detail="Farmer not found")
    
    cursor = db.execute("""
        SELECT * FROM weighing_records
        WHERE farmer_id = ?
        ORDER BY created_at DESC
        LIMIT ? OFFSET ?
    """, (farmer_id, limit, skip))
    
    records = cursor.fetchall()
    
    return {
        "farmer": dict(farmer),
        "records": [dict(row) for row in records],
        "total": len(records)
    }

