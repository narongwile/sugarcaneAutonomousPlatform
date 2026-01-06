-- =====================================================
-- Main weighing transactions table (ตาราง weighing_records)
-- เก็บข้อมูลการชั่งน้ำหนักและใบเสร็จ
-- =====================================================
CREATE TABLE IF NOT EXISTS weighing_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    record_uuid TEXT UNIQUE NOT NULL,
    
    -- ข้อมูลใบชั่ง
    ticket_no TEXT,                        -- เลขที่ใบชั่ง (012942)
    
    -- ข้อมูลผู้ขาย/เกษตรกร
    farmer_id INTEGER,
    farmer_name TEXT,                      -- ชื่อเกษตรกร
    seller_code TEXT,                      -- รหัสผู้ขาย (00)
    license_plate TEXT NOT NULL,           -- ทะเบียนรถ (83-9542)
    
    -- ข้อมูลสินค้า
    product_name TEXT DEFAULT 'อ้อยสด',    -- ประเภทสินค้า
    product_code TEXT DEFAULT '001',       -- รหัสสินค้า
    price_per_kg REAL DEFAULT 0.0,         -- ราคาต่อกิโลกรัม
    
    -- ข้อมูลน้ำหนัก
    first_weight REAL,                      -- น้ำหนักครั้งที่ 1 (เข้า)
    second_weight REAL,                     -- น้ำหนักครั้งที่ 2 (ออก)
    net_weight REAL,                        -- น้ำหนักสุทธิ
    first_weight_time DATETIME,             -- เวลาชั่งครั้งที่ 1
    second_weight_time DATETIME,            -- เวลาชั่งครั้งที่ 2
    
    -- ส่วนหักน้ำหนัก
    moisture_percent REAL DEFAULT 0.0,      -- ความชื้น (%)
    deduct_moisture_pc REAL DEFAULT 0.0,    -- หักความชื้น (%)
    deduct_moisture_kg REAL DEFAULT 0.0,    -- หักความชื้น (กก.)
    deduct_impure REAL DEFAULT 0.0,         -- หักสิ่งสกปรก (กก.)
    total_deduct_weight REAL DEFAULT 0.0,   -- รวมหักน้ำหนัก (กก.)
    net_final_weight REAL DEFAULT 0.0,      -- น้ำหนักสุทธิหลังหัก (กก.)
    
    -- ข้อมูลโกดัง
    warehouse_code TEXT DEFAULT '000000',   -- รหัสโกดัง
    
    -- การคำนวณเงิน
    amount REAL DEFAULT 0.0,                -- จำนวนเงิน (บาท)
    deduct_money REAL DEFAULT 0.0,          -- หักเงิน (บาท)
    final_money REAL DEFAULT 0.0,           -- เงินสุทธิ (บาท)
    
    -- ภาพ
    first_weight_image TEXT,                -- path รูปภาพครั้งที่ 1
    second_weight_image TEXT,               -- path รูปภาพครั้งที่ 2
    receipt_image TEXT,                     -- path รูปใบเสร็จ
    
    -- สถานะ
    status TEXT DEFAULT 'pending',          -- pending, weighing, completed, printed
    sync_status TEXT DEFAULT 'not_synced',  -- not_synced, syncing, synced, failed
    sync_attempts INTEGER DEFAULT 0,
    last_sync_attempt DATETIME,
    
    -- Timestamps
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    synced_at DATETIME
);

-- =====================================================
-- Farmer master data (ตาราง farmers)
-- เก็บข้อมูลเกษตรกร/ผู้ขาย
-- =====================================================
CREATE TABLE IF NOT EXISTS farmers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    farmer_code TEXT UNIQUE,                -- รหัสเกษตรกร (00, 01, 02, ...)
    name TEXT NOT NULL,                     -- ชื่อ-นามสกุล
    phone TEXT,                             -- เบอร์โทรศัพท์
    line_id TEXT,                           -- LINE ID
    address TEXT,                           -- ที่อยู่
    
    -- สามารถมีหลายทะเบียนรถ (เก็บเป็น JSON หรือตาราง farmer_vehicles)
    license_plates TEXT,                    -- ทะเบียนรถ (comma-separated หรือ JSON)
    
    -- Timestamps
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    sync_timestamp DATETIME
);

-- =====================================================
-- Farmer vehicles (ตาราง farmer_vehicles)
-- เก็บความสัมพันธ์ระหว่างเกษตรกรและทะเบียนรถ
-- =====================================================
CREATE TABLE IF NOT EXISTS farmer_vehicles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    farmer_id INTEGER NOT NULL,
    license_plate TEXT NOT NULL,
    is_primary INTEGER DEFAULT 0,           -- 1 = ทะเบียนหลัก
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (farmer_id) REFERENCES farmers(id),
    UNIQUE(farmer_id, license_plate)
);

-- =====================================================
-- Products (ตาราง products)
-- เก็บข้อมูลประเภทสินค้า
-- =====================================================
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_code TEXT UNIQUE NOT NULL,      -- รหัสสินค้า (001, 002, ...)
    name TEXT NOT NULL,                     -- ชื่อสินค้า (อ้อยสด, อ้อยไฟไหม้, ...)
    price_per_kg REAL DEFAULT 0.0,          -- ราคาต่อกิโลกรัม
    is_active INTEGER DEFAULT 1,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- Sync queue for background processing
-- =====================================================
CREATE TABLE IF NOT EXISTS sync_queue (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    record_uuid TEXT NOT NULL,
    operation TEXT,                         -- insert, update
    payload TEXT,                           -- JSON data
    retry_count INTEGER DEFAULT 0,
    status TEXT DEFAULT 'pending',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- System settings
-- =====================================================
CREATE TABLE IF NOT EXISTS settings (
    key TEXT PRIMARY KEY,
    value TEXT,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================
-- Indexes for performance
-- =====================================================
CREATE INDEX IF NOT EXISTS idx_weighing_license ON weighing_records(license_plate);
CREATE INDEX IF NOT EXISTS idx_weighing_ticket ON weighing_records(ticket_no);
CREATE INDEX IF NOT EXISTS idx_weighing_status ON weighing_records(status);
CREATE INDEX IF NOT EXISTS idx_weighing_created ON weighing_records(created_at);
CREATE INDEX IF NOT EXISTS idx_farmers_code ON farmers(farmer_code);
CREATE INDEX IF NOT EXISTS idx_farmer_vehicles_plate ON farmer_vehicles(license_plate);

-- =====================================================
-- Default data
-- =====================================================
INSERT OR IGNORE INTO products (product_code, name, price_per_kg) VALUES
    ('001', 'อ้อยสด', 0.0),
    ('002', 'อ้อยไฟไหม้', 0.0),
    ('003', 'อ้อยยอดดำ', 0.0);

INSERT OR IGNORE INTO settings (key, value) VALUES
    ('farm_name', 'อิศราฟาร์ม'),
    ('farm_tel', '081-877-0280, 081-980-8164'),
    ('farm_address', 'ม.2 ต.หัวทะเล อ.บำเหน็จณรงค์ จ.ชัยภูมิ'),
    ('ticket_prefix', ''),
    ('last_ticket_no', '0');

-- ข้อมูลชาวไร่ตัวอย่าง
INSERT OR IGNORE INTO farmers (id, farmer_code, name, phone, license_plates) VALUES
    (1, '01', 'ณรงค์กรณ์', '09525652', 'กท 2058');

INSERT OR IGNORE INTO farmer_vehicles (farmer_id, license_plate, is_primary) VALUES
    (1, 'กท 2058', 1);