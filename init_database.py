#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Database Initialization Script for Sugarcane Weighbridge System
สคริปต์สร้างฐานข้อมูลสำหรับระบบลานชั่งอ้อย

Usage:
    python init_database.py [--reset]

Options:
    --reset     Drop existing tables and recreate (WARNING: deletes all data)
"""

import sqlite3
import os
import sys
from pathlib import Path
from datetime import datetime

# Database path configuration
DATA_DIR = Path(__file__).parent / "data"
DB_PATH = DATA_DIR / "local.db"
SCHEMA_PATH = Path(__file__).parent / "schema.sql"


def create_data_directory():
    """Create data directory if it doesn't exist"""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    print(f"✅ Data directory: {DATA_DIR}")


def execute_schema(conn: sqlite3.Connection, reset: bool = False):
    """Execute schema.sql to create tables"""
    
    if not SCHEMA_PATH.exists():
        print(f"❌ Schema file not found: {SCHEMA_PATH}")
        sys.exit(1)
    
    cursor = conn.cursor()
    
    if reset:
        print("⚠️  Dropping existing tables...")
        cursor.execute("DROP TABLE IF EXISTS sync_queue")
        cursor.execute("DROP TABLE IF EXISTS weighing_records")
        cursor.execute("DROP TABLE IF EXISTS farmers")
        conn.commit()
    
    # Read schema
    with open(SCHEMA_PATH, 'r', encoding='utf-8') as f:
        schema_sql = f.read()
    
    # Execute entire schema using executescript (handles multiple statements)
    try:
        cursor.executescript(schema_sql)
        conn.commit()
        print("✅ Schema executed successfully")
    except sqlite3.OperationalError as e:
        if "already exists" in str(e):
            print(f"ℹ️  Tables already exist, continuing...")
        else:
            raise


def configure_for_raspberry_pi(conn: sqlite3.Connection):
    """Optimize SQLite settings for Raspberry Pi 4 with SD card"""
    cursor = conn.cursor()
    
    # Enable WAL mode for better concurrent access and SD card performance
    cursor.execute("PRAGMA journal_mode=WAL")
    
    # Reduce sync frequency (acceptable for non-critical data)
    cursor.execute("PRAGMA synchronous=NORMAL")
    
    # Increase cache size (8MB - Raspberry Pi 4 has 4-8GB RAM)
    cursor.execute("PRAGMA cache_size=-8000")
    
    # Enable memory-mapped I/O (faster reads)
    cursor.execute("PRAGMA mmap_size=268435456")  # 256MB
    
    # Store temp tables in memory
    cursor.execute("PRAGMA temp_store=MEMORY")
    
    conn.commit()
    print("✅ Raspberry Pi optimizations applied (WAL mode, cache, mmap)")


def create_indexes(conn: sqlite3.Connection):
    """Create indexes for faster queries"""
    cursor = conn.cursor()
    
    indexes = [
        "CREATE INDEX IF NOT EXISTS idx_weighing_license_plate ON weighing_records(license_plate)",
        "CREATE INDEX IF NOT EXISTS idx_weighing_status ON weighing_records(status)",
        "CREATE INDEX IF NOT EXISTS idx_weighing_created_at ON weighing_records(created_at)",
        "CREATE INDEX IF NOT EXISTS idx_weighing_farmer_id ON weighing_records(farmer_id)",
        "CREATE INDEX IF NOT EXISTS idx_sync_queue_status ON sync_queue(status)",
        "CREATE INDEX IF NOT EXISTS idx_farmers_name ON farmers(name)"
    ]
    
    for idx_sql in indexes:
        cursor.execute(idx_sql)
    
    conn.commit()
    print("✅ Indexes created for faster queries")


def seed_sample_farmers(conn: sqlite3.Connection):
    """Add sample farmer data for testing"""
    cursor = conn.cursor()
    
    # Check if farmers already exist
    cursor.execute("SELECT COUNT(*) FROM farmers")
    count = cursor.fetchone()[0]
    
    if count > 0:
        print(f"ℹ️  Farmers table already has {count} records, skipping seed")
        return
    
    sample_farmers = [
        (1, "สมชาย ใจดี", "081-234-5678", "somchai_line", "123 หมู่ 5 ต.บ้านนา อ.เมือง จ.ขอนแก่น"),
        (2, "สมหญิง รักไร่", "089-876-5432", "somying_line", "456 หมู่ 3 ต.หนองไผ่ อ.เมือง จ.ขอนแก่น"),
        (3, "ประสิทธิ์ พืชไร่", "085-111-2222", "prasit_line", "789 หมู่ 7 ต.บ้านไร่ อ.น้ำพอง จ.ขอนแก่น"),
        (4, "มานะ ชาวนา", "086-333-4444", "mana_line", "321 หมู่ 2 ต.ท่าพระ อ.เมือง จ.ขอนแก่น"),
        (5, "วิไล อ้อยหวาน", "087-555-6666", "wilai_line", "654 หมู่ 8 ต.บึงเนียม อ.เมือง จ.ขอนแก่น"),
    ]
    
    cursor.executemany("""
        INSERT INTO farmers (id, name, phone, line_id, address, sync_timestamp)
        VALUES (?, ?, ?, ?, ?, ?)
    """, [(f[0], f[1], f[2], f[3], f[4], datetime.now()) for f in sample_farmers])
    
    conn.commit()
    print(f"✅ Added {len(sample_farmers)} sample farmers")


def verify_database(conn: sqlite3.Connection):
    """Verify database was created correctly"""
    cursor = conn.cursor()
    
    # Check tables exist
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
    tables = [row[0] for row in cursor.fetchall()]
    
    expected_tables = ['farmers', 'sync_queue', 'weighing_records']
    
    print("\n📊 Database Verification:")
    print(f"   Tables: {', '.join(tables)}")
    
    for table in expected_tables:
        if table in tables:
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            count = cursor.fetchone()[0]
            print(f"   ✓ {table}: {count} records")
        else:
            print(f"   ✗ {table}: MISSING")
    
    # Check WAL mode
    cursor.execute("PRAGMA journal_mode")
    mode = cursor.fetchone()[0]
    print(f"   Journal mode: {mode}")


def main():
    """Main initialization function"""
    reset = '--reset' in sys.argv
    
    print("=" * 60)
    print("🏭 Sugarcane Weighbridge Database Initialization")
    print("   ระบบลานชั่งอ้อยอัตโนมัติ - สร้างฐานข้อมูล")
    print("=" * 60)
    print()
    
    if reset:
        print("⚠️  WARNING: Reset mode - all data will be deleted!")
        response = input("Are you sure? (yes/no): ")
        if response.lower() != 'yes':
            print("Cancelled.")
            sys.exit(0)
    
    # Step 1: Create data directory
    create_data_directory()
    
    # Step 2: Connect to database
    print(f"📁 Database path: {DB_PATH}")
    conn = sqlite3.connect(DB_PATH)
    
    try:
        # Step 3: Execute schema
        execute_schema(conn, reset=reset)
        
        # Step 4: Configure for Raspberry Pi
        configure_for_raspberry_pi(conn)
        
        # Step 5: Create indexes
        create_indexes(conn)
        
        # Step 6: Seed sample data
        seed_sample_farmers(conn)
        
        # Step 7: Verify
        verify_database(conn)
        
        print()
        print("=" * 60)
        print("✅ Database initialization complete!")
        print("   พร้อมใช้งานบน Raspberry Pi 4")
        print("=" * 60)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        conn.rollback()
        sys.exit(1)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
