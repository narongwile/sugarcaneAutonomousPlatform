# api/settings_endpoints.py
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Any, Optional, List
from config.config_manager import ConfigurationManager
from auth.rbac import require_permission, Permission
import sqlite3
import os

router = APIRouter()

class SettingUpdate(BaseModel):
    key_path: str
    value: Any  # Can be any type (str, int, float, bool, dict, list)

class ProductPrice(BaseModel):
    product_code: str
    price_per_kg: float

class ProductPriceUpdate(BaseModel):
    prices: List[ProductPrice]

def get_db_path():
    """Get database path"""
    return os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'local.db')

@router.get("/settings")
async def get_all_settings(config_manager: ConfigurationManager = Depends()):
    """Get all configuration settings"""
    return config_manager.config

@router.get("/settings/{key_path}")
async def get_setting(key_path: str, config_manager: ConfigurationManager = Depends()):
    """Get specific setting"""
    value = config_manager.get(key_path)
    if value is None:
        raise HTTPException(status_code=404, detail="Setting not found")
    return {"key": key_path, "value": value}

@router.put("/settings")
@require_permission(Permission.SYSTEM_CONFIG)
async def update_setting(
    setting: SettingUpdate,
    config_manager: ConfigurationManager = Depends(),
    user_role: str = None
):
    """Update configuration setting"""
    try:
        config_manager.set(setting.key_path, setting.value)
        
        # Validate after update
        errors = config_manager.validate_configuration()
        if errors:
            return {"status": "warning", "errors": errors}
        
        return {"status": "success", "message": "Setting updated"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/settings/validate")
async def validate_settings(config_manager: ConfigurationManager = Depends()):
    """Validate current configuration"""
    errors = config_manager.validate_configuration()
    return {
        "valid": len(errors) == 0,
        "errors": errors
    }

# =====================================================
# Product Price Management - ราคารับซื้อสินค้า
# =====================================================

@router.get("/products")
async def get_products():
    """
    Get all products with prices
    ดึงข้อมูลสินค้าและราคาทั้งหมด
    """
    try:
        conn = sqlite3.connect(get_db_path())
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT product_code, name, price_per_kg, is_active
            FROM products
            ORDER BY product_code
        """)
        
        products = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        return {"products": products}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/products/prices")
async def update_product_prices(update: ProductPriceUpdate):
    """
    Update product prices
    อัพเดทราคารับซื้อสินค้า
    """
    try:
        conn = sqlite3.connect(get_db_path())
        cursor = conn.cursor()
        
        updated = []
        for item in update.prices:
            cursor.execute("""
                UPDATE products 
                SET price_per_kg = ? 
                WHERE product_code = ?
            """, (item.price_per_kg, item.product_code))
            
            if cursor.rowcount > 0:
                updated.append({
                    "product_code": item.product_code,
                    "new_price": item.price_per_kg
                })
        
        conn.commit()
        conn.close()
        
        return {
            "success": True,
            "message": f"อัพเดทราคาสำเร็จ {len(updated)} รายการ",
            "updated": updated
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/products/{product_code}/price")
async def update_single_product_price(product_code: str, price: float):
    """
    Update single product price
    อัพเดทราคาสินค้าตัวเดียว
    """
    try:
        conn = sqlite3.connect(get_db_path())
        cursor = conn.cursor()
        
        cursor.execute("""
            UPDATE products 
            SET price_per_kg = ? 
            WHERE product_code = ?
        """, (price, product_code))
        
        if cursor.rowcount == 0:
            conn.close()
            raise HTTPException(status_code=404, detail="ไม่พบสินค้า")
        
        conn.commit()
        conn.close()
        
        return {
            "success": True,
            "message": f"อัพเดทราคาสินค้า {product_code} เป็น {price} บาท/กก."
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))