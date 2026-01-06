BEGIN TRANSACTION;
CREATE TABLE farmers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT,
    line_id TEXT,
    address TEXT,
    sync_timestamp DATETIME
);
INSERT INTO "farmers" VALUES(1,'สมชาย ใจดี','081-234-5678','somchai_line','123 หมู่ 5 ต.บ้านนา อ.เมือง จ.ขอนแก่น','2025-12-07 11:45:41.291491');
INSERT INTO "farmers" VALUES(2,'สมหญิง รักไร่','089-876-5432','somying_line','456 หมู่ 3 ต.หนองไผ่ อ.เมือง จ.ขอนแก่น','2025-12-07 11:45:41.291527');
INSERT INTO "farmers" VALUES(3,'ประสิทธิ์ พืชไร่','085-111-2222','prasit_line','789 หมู่ 7 ต.บ้านไร่ อ.น้ำพอง จ.ขอนแก่น','2025-12-07 11:45:41.291529');
INSERT INTO "farmers" VALUES(4,'มานะ ชาวนา','086-333-4444','mana_line','321 หมู่ 2 ต.ท่าพระ อ.เมือง จ.ขอนแก่น','2025-12-07 11:45:41.291531');
INSERT INTO "farmers" VALUES(5,'วิไล อ้อยหวาน','087-555-6666','wilai_line','654 หมู่ 8 ต.บึงเนียม อ.เมือง จ.ขอนแก่น','2025-12-07 11:45:41.291533');
CREATE TABLE sync_queue (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    record_uuid TEXT NOT NULL,
    operation TEXT, -- insert, update
    payload JSON,
    retry_count INTEGER DEFAULT 0,
    status TEXT DEFAULT 'pending',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE weighing_records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    record_uuid TEXT UNIQUE NOT NULL,
    license_plate TEXT NOT NULL,
    farmer_id INTEGER,
    farmer_name TEXT,
    first_weight REAL,
    second_weight REAL,
    net_weight REAL,
    first_weight_time DATETIME,
    second_weight_time DATETIME,
    first_weight_image BLOB,
    second_weight_image BLOB,
    status TEXT DEFAULT 'pending', -- pending, completed, synced
    sync_status TEXT DEFAULT 'not_synced',
    sync_attempts INTEGER DEFAULT 0,
    last_sync_attempt DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    synced_at DATETIME
);
CREATE INDEX idx_weighing_license_plate ON weighing_records(license_plate);
CREATE INDEX idx_weighing_status ON weighing_records(status);
CREATE INDEX idx_weighing_created_at ON weighing_records(created_at);
CREATE INDEX idx_weighing_farmer_id ON weighing_records(farmer_id);
CREATE INDEX idx_sync_queue_status ON sync_queue(status);
CREATE INDEX idx_farmers_name ON farmers(name);
DELETE FROM "sqlite_sequence";
COMMIT;
