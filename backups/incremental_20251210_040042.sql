BEGIN TRANSACTION;
CREATE TABLE farmer_vehicles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    farmer_id INTEGER NOT NULL,
    license_plate TEXT NOT NULL,
    is_primary INTEGER DEFAULT 0,           -- 1 = ทะเบียนหลัก
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (farmer_id) REFERENCES farmers(id),
    UNIQUE(farmer_id, license_plate)
);
INSERT INTO "farmer_vehicles" VALUES(1,1,'กท 2058',1,'2025-12-07 13:51:58');
INSERT INTO "farmer_vehicles" VALUES(2,2,'ยบ',1,'2025-12-07 15:43:24');
INSERT INTO "farmer_vehicles" VALUES(3,3,'กข-1234',1,'2025-12-07 17:27:27');
INSERT INTO "farmer_vehicles" VALUES(4,4,'ววว123',1,'2025-12-07 18:27:50');
INSERT INTO "farmer_vehicles" VALUES(5,5,'บท-5678',1,'2025-12-07 19:05:54');
INSERT INTO "farmer_vehicles" VALUES(6,6,'ขก-9999',1,'2025-12-07 21:07:34');
INSERT INTO "farmer_vehicles" VALUES(7,7,'5698',1,'2025-12-08 19:50:20');
INSERT INTO "farmer_vehicles" VALUES(8,8,'1กว-8888',1,'2025-12-08 19:52:22');
INSERT INTO "farmer_vehicles" VALUES(9,9,'111',1,'2025-12-09 15:58:03');
INSERT INTO "farmer_vehicles" VALUES(10,10,'2กย9309',1,'2025-12-09 16:22:05');
INSERT INTO "farmer_vehicles" VALUES(11,11,'5555',1,'2025-12-09 16:46:12');
CREATE TABLE farmers (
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
INSERT INTO "farmers" VALUES(1,'01','ณรงค์กรณ์','09525652',NULL,NULL,'กท 2058','2025-12-07 13:51:58','2025-12-07 13:51:58',NULL);
INSERT INTO "farmers" VALUES(2,NULL,'ยบบบบบ','56435',NULL,NULL,'ยบ','2025-12-07 15:43:24','2025-12-07 15:43:24','2025-12-07 15:43:24');
INSERT INTO "farmers" VALUES(3,NULL,'asdfas','054678',NULL,NULL,'กข-1234','2025-12-07 17:27:27','2025-12-07 17:27:27','2025-12-07 17:27:27');
INSERT INTO "farmers" VALUES(4,NULL,'ยนวบ','432456',NULL,NULL,'ววว123','2025-12-07 18:27:50','2025-12-07 18:27:50','2025-12-07 18:27:50');
INSERT INTO "farmers" VALUES(5,NULL,'บททททท','5678910',NULL,NULL,'บท-5678','2025-12-07 19:05:54','2025-12-07 19:05:54','2025-12-07 19:05:54');
INSERT INTO "farmers" VALUES(6,NULL,'9999','99999999',NULL,NULL,'ขก-9999','2025-12-07 21:07:34','2025-12-07 21:07:34','2025-12-07 21:07:34');
INSERT INTO "farmers" VALUES(7,NULL,'wqerw','01654',NULL,NULL,'5698','2025-12-08 19:50:20','2025-12-08 19:50:20','2025-12-08 19:50:20');
INSERT INTO "farmers" VALUES(8,NULL,'ยนวบ',NULL,NULL,NULL,'1กว-8888','2025-12-08 19:52:22','2025-12-08 19:52:22','2025-12-08 19:52:22');
INSERT INTO "farmers" VALUES(9,NULL,'11','111111111111',NULL,NULL,'111','2025-12-09 15:58:03','2025-12-09 15:58:03','2025-12-09 15:58:03');
INSERT INTO "farmers" VALUES(10,NULL,'อิศรา บัวนารถ','0818770280',NULL,NULL,'2กย9309','2025-12-09 16:22:05','2025-12-09 16:22:05','2025-12-09 16:22:05');
INSERT INTO "farmers" VALUES(11,NULL,'อิศรา','081877',NULL,NULL,'5555','2025-12-09 16:46:12','2025-12-09 16:46:12','2025-12-09 16:46:12');
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_code TEXT UNIQUE NOT NULL,      -- รหัสสินค้า (001, 002, ...)
    name TEXT NOT NULL,                     -- ชื่อสินค้า (อ้อยสด, อ้อยไฟไหม้, ...)
    price_per_kg REAL DEFAULT 0.0,          -- ราคาต่อกิโลกรัม
    is_active INTEGER DEFAULT 1,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO "products" VALUES(1,'001','อ้อยสด',0.8,1,'2025-12-07 13:51:57');
INSERT INTO "products" VALUES(2,'002','อ้อยไฟไหม้',0.0,1,'2025-12-07 13:51:57');
INSERT INTO "products" VALUES(3,'003','อ้อยยอดดำ',0.0,1,'2025-12-07 13:51:57');
CREATE TABLE settings (
    key TEXT PRIMARY KEY,
    value TEXT,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO "settings" VALUES('farm_name','อิศราฟาร์ม','2025-12-07 13:51:57');
INSERT INTO "settings" VALUES('farm_tel','081-877-0280, 081-980-8164','2025-12-07 13:51:57');
INSERT INTO "settings" VALUES('farm_address','ม.2 ต.หัวทะเล อ.บำเหน็จณรงค์ จ.ชัยภูมิ','2025-12-07 13:51:57');
INSERT INTO "settings" VALUES('ticket_prefix','','2025-12-07 13:51:57');
INSERT INTO "settings" VALUES('last_ticket_no','0','2025-12-07 13:51:57');
INSERT INTO "settings" VALUES('last_ticket_date','20251210','2025-12-10 01:04:25');
INSERT INTO "settings" VALUES('last_ticket_seq','13','2025-12-10 01:04:25');
CREATE TABLE sync_queue (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    record_uuid TEXT NOT NULL,
    operation TEXT,                         -- insert, update
    payload TEXT,                           -- JSON data
    retry_count INTEGER DEFAULT 0,
    status TEXT DEFAULT 'pending',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE weighing_records (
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
INSERT INTO "weighing_records" VALUES(1,'7c608d56-61e5-44c2-8be9-44b824665e12','20251208001',1,'ณรงค์กรณ์',NULL,'20','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-07 17:24:09','2025-12-07 17:24:18',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 17:24:09','2025-12-07 17:24:09',NULL);
INSERT INTO "weighing_records" VALUES(2,'ff0b13f0-83d0-4621-950a-e136ba44aa38','20251208002',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,21145.0,21145.0,0.0,'2025-12-07 17:25:09','2025-12-07 17:25:33',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 17:25:09','2025-12-07 17:25:09',NULL);
INSERT INTO "weighing_records" VALUES(3,'eda013e1-36d4-4580-8179-e1af6c71d84b','20251208003',1,'ณรงค์กรณ์',NULL,'กท 2058','อ้อยสด','001',0.0,0.0,19570.0,19570.0,'2025-12-07 17:26:39','2025-12-07 17:26:51',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 17:26:39','2025-12-07 17:26:39',NULL);
INSERT INTO "weighing_records" VALUES(4,'81d1f87e-8764-4578-8047-eceadd53cd75','20251208004',3,'asdfas',NULL,'กข-1234','อ้อยสด','001',0.0,7153.0,NULL,NULL,'2025-12-07 17:27:35',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-07 17:27:35','2025-12-07 17:27:35',NULL);
INSERT INTO "weighing_records" VALUES(5,'bd4ca046-1afa-4c2d-b54b-51732f1875d8','20251208005',3,'asdfas',NULL,'กข-1234','อ้อยสด','001',0.0,28554.0,15540.0,13014.0,'2025-12-07 17:27:40','2025-12-07 17:27:49',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 17:27:40','2025-12-07 17:27:40',NULL);
INSERT INTO "weighing_records" VALUES(6,'87382b38-2853-4318-a179-7a87a908ced6','20251208006',1,'ณรงค์กรณ์',NULL,'กท2058','อ้อยสด','001',0.0,0.0,NULL,NULL,'2025-12-07 17:46:34',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-07 17:46:34','2025-12-07 17:46:34',NULL);
INSERT INTO "weighing_records" VALUES(7,'c6e959ab-d74f-40c9-867e-5f92d4f245da','20251208007',1,'ณรงค์กรณ์',NULL,'กท2058','อ้อยสด','001',0.0,24171.0,29321.0,5150.0,'2025-12-07 17:46:39','2025-12-07 17:46:47',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 17:46:39','2025-12-07 17:46:39',NULL);
INSERT INTO "weighing_records" VALUES(8,'e8940629-a0e4-4544-aaaa-48fcc02d1917','20251208008',1,'ณรงค์กรณ์',NULL,'20','อ้อยสด','001',0.0,29321.0,29321.0,0.0,'2025-12-07 17:47:35','2025-12-07 17:47:37',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 17:47:35','2025-12-07 17:47:35',NULL);
INSERT INTO "weighing_records" VALUES(9,'d1991fdf-4d00-41b9-b8f7-5b78d4869141','20251208009',1,'ณรงค์กรณ์',NULL,'2','อ้อยสด','001',0.0,13431.0,18281.0,4850.0,'2025-12-07 17:47:55','2025-12-07 17:47:57',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 17:47:55','2025-12-07 17:47:55',NULL);
INSERT INTO "weighing_records" VALUES(10,'68a92aa2-de3b-4c3a-82f7-0ddc0e2727e3','20251208010',1,'ณรงค์กรณ์',NULL,'กท 2058','อ้อยสด','001',0.0,0.0,33727.0,33727.0,'2025-12-07 17:57:59','2025-12-07 17:58:06',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 17:57:59','2025-12-07 17:57:59',NULL);
INSERT INTO "weighing_records" VALUES(11,'77a23d23-ed05-4c02-a33a-940a133c0d8a','20251208011',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,28873.0,7623.0,21250.0,'2025-12-07 18:03:37','2025-12-07 18:03:43',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 18:03:37','2025-12-07 18:03:37',NULL);
INSERT INTO "weighing_records" VALUES(12,'3c517c62-0418-42c4-8f14-10bbd739c4c7','20251208012',2,'ยบบบบบ',NULL,'ย','อ้อยสด','001',0.0,27951.0,17131.0,10820.0,'2025-12-07 18:08:33','2025-12-07 18:08:42',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 18:08:33','2025-12-07 18:08:33',NULL);
INSERT INTO "weighing_records" VALUES(13,'d241e329-abfb-480b-b5a4-186b1712f032','20251208013',4,'ยนวบ',NULL,'ววว123','อ้อยสด','001',0.0,30329.0,30329.0,0.0,'2025-12-08 01:28:11','2025-12-08 01:28:17',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 18:28:11','2025-12-07 18:28:11',NULL);
INSERT INTO "weighing_records" VALUES(14,'5caef394-2c5c-42a5-82f0-45f4851d397b','20251208014',1,'ณรงค์กรณ์',NULL,'กท 2058','อ้อยสด','001',0.0,0.0,NULL,NULL,'2025-12-08 01:33:43',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-07 18:33:43','2025-12-07 18:33:43',NULL);
INSERT INTO "weighing_records" VALUES(15,'a9f48b9b-312f-494f-8d59-1ed51c1875c7','20251208015',1,'ณรงค์กรณ์',NULL,'กท 2058','อ้อยสด','001',0.0,32717.0,23845.0,8872.0,'2025-12-08 01:34:14','2025-12-08 01:34:25',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 18:34:14','2025-12-07 18:34:14',NULL);
INSERT INTO "weighing_records" VALUES(16,'78dbe541-8e4d-4178-b2fb-53756f0ac7da','20251208016',5,'บททททท',NULL,'บท-5678','อ้อยสด','001',0.0,31874.0,24833.0,7041.0,'2025-12-08 02:06:05','2025-12-08 02:06:17',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 19:06:05','2025-12-07 19:06:05',NULL);
INSERT INTO "weighing_records" VALUES(17,'5f983af2-134d-4493-a9cf-3f45386cddff','20251208017',1,'ณรงค์กรณ์',NULL,'กท 2058','อ้อยสด','001',0.0,30991.0,18774.0,12217.0,'2025-12-08 02:08:13','2025-12-08 02:08:19',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 19:08:13','2025-12-07 19:08:13',NULL);
INSERT INTO "weighing_records" VALUES(18,'4fd9ba95-5f77-4cb8-a3a3-cf980340b6bc','20251208018',1,'ณรงค์กรณ์',NULL,'ก','อ้อยสด','001',0.0,32985.0,15643.0,17342.0,'2025-12-08 02:14:57','2025-12-08 02:15:04',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 19:14:57','2025-12-07 19:14:57',NULL);
INSERT INTO "weighing_records" VALUES(19,'d428ccd5-a6df-4040-a413-686ee324efeb','20251208019',2,'ยบบบบบ',NULL,'บ','อ้อยสด','001',0.0,15643.0,19641.0,3998.0,'2025-12-08 02:15:38','2025-12-08 02:15:45',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 19:15:38','2025-12-07 19:15:38',NULL);
INSERT INTO "weighing_records" VALUES(20,'5c50b8b1-30cd-4ecf-8cc4-af3980dbf11d','20251208020',3,'asdfas',NULL,'กข','อ้อยสด','001',0.0,0.0,NULL,NULL,'2025-12-08 02:23:26',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-07 19:23:26','2025-12-07 19:23:26',NULL);
INSERT INTO "weighing_records" VALUES(21,'6c09ec4b-9a14-4004-84a4-5c33a5334aa9','20251208021',3,'asdfas',NULL,'กข','อ้อยสด','001',0.0,30741.0,20666.0,10075.0,'2025-12-08 02:23:33','2025-12-08 02:23:38',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 19:23:33','2025-12-07 19:23:33',NULL);
INSERT INTO "weighing_records" VALUES(22,'e0876c36-c98d-4896-a74b-fac32065438e','20251208022',1,'ณรงค์กรณ์',NULL,'ก','อ้อยสด','001',0.0,33595.0,25212.0,8383.0,'2025-12-08 02:31:49','2025-12-08 02:31:55',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 19:31:49','2025-12-07 19:31:49',NULL);
INSERT INTO "weighing_records" VALUES(23,'f0f9a0de-f16e-4955-b40e-9fbb917a623f','20251208023',1,'ณรงค์กรณ์',NULL,'กท2058','อ้อยสด','001',0.0,25212.0,32118.0,6906.0,'2025-12-08 02:32:58','2025-12-08 02:33:17',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 19:32:58','2025-12-07 19:32:58',NULL);
INSERT INTO "weighing_records" VALUES(24,'4170527c-51bb-49fd-aa68-c822790e3ed1','20251208024',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,29241.0,34152.0,4911.0,'2025-12-08 02:55:43','2025-12-08 02:55:43',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 19:55:43','2025-12-07 19:55:43',NULL);
INSERT INTO "weighing_records" VALUES(25,'ad38d1c8-b739-4f2a-afe6-1d0c1bbf886a','20251208025',1,'ณรงค์กรณ์',NULL,'กท 2058','อ้อยสด','001',0.0,34630.0,17555.0,17075.0,'2025-12-08 03:11:27','2025-12-08 03:11:35',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 20:11:27','2025-12-07 20:11:27',NULL);
INSERT INTO "weighing_records" VALUES(26,'9f07acff-6686-4bb4-b89a-dc381c973e77','20251208026',1,'ณรงค์กรณ์',NULL,'ก','อ้อยสด','001',0.0,0.0,NULL,NULL,'2025-12-08 03:15:30',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-07 20:15:30','2025-12-07 20:15:30',NULL);
INSERT INTO "weighing_records" VALUES(27,'e8425545-a8b7-4940-b6e4-0114d0404cb7','20251208027',1,'ณรงค์กรณ์',NULL,'ก','อ้อยสด','001',0.0,6770.0,24818.0,18048.0,'2025-12-08 03:15:53','2025-12-08 03:16:26',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 20:15:53','2025-12-07 20:15:53',NULL);
INSERT INTO "weighing_records" VALUES(28,'791712d9-2302-432a-9d85-1b85d77667b6','20251208028',1,'ณรงค์กรณ์',NULL,'20','อ้อยสด','001',0.0,31739.0,30062.0,1677.0,'2025-12-08 03:21:16','2025-12-08 03:23:01',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 20:21:16','2025-12-07 20:21:16',NULL);
INSERT INTO "weighing_records" VALUES(29,'16a2960c-d8de-40a9-a890-81931f4f8694','20251208029',1,'ณรงค์กรณ์',NULL,'กท 2058','อ้อยสด','001',0.0,34829.0,10619.0,24210.0,'2025-12-08 03:32:09','2025-12-08 03:32:15',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 20:32:09','2025-12-07 20:32:09',NULL);
INSERT INTO "weighing_records" VALUES(30,'35497ec3-b62f-4526-a804-1176d7907bc6','20251208030',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,34903.0,24113.0,10790.0,'2025-12-08 03:35:45','2025-12-08 03:35:52',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 20:35:45','2025-12-07 20:35:45',NULL);
INSERT INTO "weighing_records" VALUES(31,'48a4f251-6044-4b65-97fd-888dcb98bd96','20251208031',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,34103.0,19783.0,14320.0,'2025-12-08 03:39:42','2025-12-08 03:39:47',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 20:39:42','2025-12-07 20:39:42',NULL);
INSERT INTO "weighing_records" VALUES(32,'3853eb6d-3266-497f-84e9-d4d1f0fc7aca','20251208032',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,29972.0,12178.0,17794.0,'2025-12-08 03:44:52','2025-12-08 03:44:56',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 20:44:52','2025-12-07 20:44:52',NULL);
INSERT INTO "weighing_records" VALUES(33,'000d36de-9da5-490c-bbfb-9857587e9aef','20251208033',1,'ณรงค์กรณ์',NULL,'กท2058','อ้อยสด','001',0.0,33152.0,20947.0,12205.0,'2025-12-08 03:46:40','2025-12-08 03:46:51',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 20:46:40','2025-12-07 20:46:40',NULL);
INSERT INTO "weighing_records" VALUES(34,'49bbe117-7b8d-409a-bb71-119223cf271b','20251208034',1,'ณรงค์กรณ์',NULL,'กท2058','อ้อยสด','001',0.0,31523.0,11152.0,20371.0,'2025-12-08 03:50:04','2025-12-08 03:50:17',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 20:50:04','2025-12-07 20:50:04',NULL);
INSERT INTO "weighing_records" VALUES(35,'d482c0b6-6c55-4fca-836c-daf8ce8601bf','20251208035',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,32035.0,28389.0,3646.0,'2025-12-08 03:50:43','2025-12-08 03:50:47',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 20:50:43','2025-12-07 20:50:43',NULL);
INSERT INTO "weighing_records" VALUES(36,'0af11b56-2ccb-4769-ad9d-618caa377a12','20251208036',1,'ณรงค์กรณ์',NULL,'กท 2058','อ้อยสด','001',0.0,33364.0,15016.0,18348.0,'2025-12-08 03:59:41','2025-12-08 04:00:04',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 20:59:41','2025-12-07 20:59:41',NULL);
INSERT INTO "weighing_records" VALUES(37,'a6495589-8928-4780-b01f-d38166f926cc','20251208037',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,27868.0,26734.0,1134.0,'2025-12-08 04:00:55','2025-12-08 04:01:00',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 21:00:55','2025-12-07 21:00:55',NULL);
INSERT INTO "weighing_records" VALUES(38,'605d1e8f-767d-45c5-a69a-b89ad860b3d1','20251208038',6,'9999',NULL,'ขก-9999','อ้อยสด','001',0.0,32704.0,11819.0,20885.0,'2025-12-08 04:07:47','2025-12-08 04:07:58',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 21:07:47','2025-12-07 21:07:47',NULL);
INSERT INTO "weighing_records" VALUES(39,'473def42-e923-4223-a01b-a4740ee2b1bf','20251208039',1,'ณรงค์กรณ์',NULL,'กท 2058','อ้อยสด','001',0.0,32696.0,29140.0,3556.0,'2025-12-08 04:09:33','2025-12-08 04:09:37',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 21:09:33','2025-12-07 21:09:33',NULL);
INSERT INTO "weighing_records" VALUES(40,'c3276873-6432-4836-8927-c3dd42157430','20251208040',1,'ณรงค์กรณ์',NULL,'กท 2058','อ้อยสด','001',0.0,32118.0,14373.0,17745.0,'2025-12-08 04:20:34','2025-12-08 04:20:39',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 21:20:34','2025-12-07 21:20:34',NULL);
INSERT INTO "weighing_records" VALUES(41,'a13648f7-4405-4d1d-9a1d-be765fa636af','20251208041',2,'ยบบบบบ',NULL,'บ','อ้อยสด','001',0.0,34001.0,19935.0,14066.0,'2025-12-08 04:21:25','2025-12-08 04:21:28',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 21:21:25','2025-12-07 21:21:25',NULL);
INSERT INTO "weighing_records" VALUES(42,'edd1f614-388d-4548-8cb4-9a8c22be1d42','20251208042',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,33244.0,8378.0,24866.0,'2025-12-08 04:21:45','2025-12-08 04:23:13',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 21:21:45','2025-12-07 21:21:45',NULL);
INSERT INTO "weighing_records" VALUES(43,'d0b4509d-7c02-4774-ae24-b997a85469f7','20251208043',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,32942.0,9030.0,23912.0,'2025-12-08 04:23:42','2025-12-08 04:23:55',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 21:23:42','2025-12-07 21:23:42',NULL);
INSERT INTO "weighing_records" VALUES(44,'180526a6-e9ef-49d2-8600-a98f7db82f0b','20251208044',3,'asdfas',NULL,'กข-1234','อ้อยสด','001',0.0,31770.0,19183.0,12587.0,'2025-12-08 04:41:14','2025-12-08 04:41:46',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 21:41:14','2025-12-07 21:41:14',NULL);
INSERT INTO "weighing_records" VALUES(45,'113894ab-6897-4048-bb49-c7aa726a6446','20251208045',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,17587.0,34432.0,16845.0,'2025-12-08 05:20:42','2025-12-08 05:21:30',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-07 22:20:42','2025-12-07 22:20:42',NULL);
INSERT INTO "weighing_records" VALUES(46,'47c58d24-9abd-495d-a990-c5fa3f994bc4','20251208046',2,'ยบบบบบ',NULL,'บ','อ้อยสด','001',0.0,34432.0,NULL,NULL,'2025-12-08 05:22:53',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-07 22:22:53','2025-12-07 22:22:53',NULL);
INSERT INTO "weighing_records" VALUES(47,'a94b1828-00b0-4bce-a40c-f3d4d91021d7','20251208047',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,0.0,NULL,NULL,'2025-12-08 21:24:04',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-08 14:24:04','2025-12-08 14:24:04',NULL);
INSERT INTO "weighing_records" VALUES(48,'6074fddf-579c-4002-9edd-118a3ff11e27','20251208048',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,24485.0,5990.0,18495.0,'2025-12-08 21:24:10','2025-12-08 21:24:14',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-08 14:24:10','2025-12-08 14:24:10',NULL);
INSERT INTO "weighing_records" VALUES(49,'48596dbe-6f21-4654-8f0a-a1a41d4aa6e8','20251208049',1,'ณรงค์กรณ์',NULL,'กท20','อ้อยสด','001',0.0,0.0,NULL,NULL,'2025-12-08 21:29:52',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-08 14:29:52','2025-12-08 14:29:52',NULL);
INSERT INTO "weighing_records" VALUES(50,'9f8a91c6-0c84-4928-a89a-60f18d1e4dc8','20251208050',1,'ณรงค์กรณ์',NULL,'กท20','อ้อยสด','001',0.0,30262.0,31491.0,1229.0,'2025-12-08 21:30:01','2025-12-08 21:30:43',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-08 14:30:01','2025-12-08 14:30:01',NULL);
INSERT INTO "weighing_records" VALUES(51,'bfa4480f-27ea-43f1-8ebd-1a62442666f1','20251208051',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,32864.0,NULL,NULL,'2025-12-08 21:31:01',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-08 14:31:01','2025-12-08 14:31:01',NULL);
INSERT INTO "weighing_records" VALUES(52,'333f83eb-e36a-4804-8561-5bab1e5d4899','20251208052',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,14482.0,11709.0,2773.0,'2025-12-08 21:31:10','2025-12-08 21:31:59',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-08 14:31:10','2025-12-08 14:31:10',NULL);
INSERT INTO "weighing_records" VALUES(53,'19c7613c-c6df-4ab5-a58f-939b953a0529','20251208053',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,6613.0,16661.0,10048.0,'2025-12-08 21:33:34','2025-12-08 21:33:37',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-08 14:33:34','2025-12-08 14:33:34',NULL);
INSERT INTO "weighing_records" VALUES(54,'cd5e7151-6a4a-41bc-abd1-986e2025b393','20251208054',NULL,'',NULL,'ขก-9999','อ้อยสด','001',0.0,13955.0,22598.0,8643.0,'2025-12-08 23:37:09','2025-12-08 23:37:14',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-08 16:37:09','2025-12-08 16:37:09',NULL);
INSERT INTO "weighing_records" VALUES(55,'12c255d3-2e00-4444-8c57-574550e4fdf9','20251208055',NULL,'',NULL,'1กว-8888','อ้อยสด','001',0.0,12853.0,18470.0,5617.0,'2025-12-08 23:40:14','2025-12-08 23:40:17',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-08 16:40:14','2025-12-08 16:40:14',NULL);
INSERT INTO "weighing_records" VALUES(56,'56f3377f-848f-4009-a3a3-8959a57a3e75','20251208056',1,'ณรงค์กรณ์',NULL,'กท 2058','อ้อยสด','001',0.0,12725.0,6314.0,6411.0,'2025-12-08 23:48:02','2025-12-08 23:48:06',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-08 16:48:02','2025-12-08 16:48:02',NULL);
INSERT INTO "weighing_records" VALUES(57,'8a7b95c2-e985-4404-b244-9edef8c9ddca','20251208057',3,'asdfas',NULL,'กข-1234','อ้อยสด','001',0.0,17853.0,19204.0,1351.0,'2025-12-08 23:49:37','2025-12-08 23:49:41',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-08 16:49:37','2025-12-08 16:49:37',NULL);
INSERT INTO "weighing_records" VALUES(58,'0adf9628-0027-442f-8d32-8d7997aff974','20251209001',7,'wqerw',NULL,'5698','อ้อยสด','001',0.0,21284.0,12705.0,8579.0,'2025-12-09 02:51:34','2025-12-09 02:51:56',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-08 19:51:34','2025-12-08 19:51:34',NULL);
INSERT INTO "weighing_records" VALUES(59,'8fbfee6d-c2eb-4b32-b92d-f979d0dab140','20251209002',8,'ยนวบ',NULL,'1กว-8888','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-09 02:53:01','2025-12-09 02:53:05',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-08 19:53:01','2025-12-08 19:53:01',NULL);
INSERT INTO "weighing_records" VALUES(60,'f1dee102-2fd7-4507-811e-9276e23470d1','20251209003',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,30.0,90.0,60.0,'2025-12-09 21:23:23','2025-12-09 21:23:44',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 14:23:23','2025-12-09 14:23:23',NULL);
INSERT INTO "weighing_records" VALUES(61,'98ee9669-e87a-4931-9166-3792ccdb3079','20251209004',5,'บททททท',NULL,'บท-5678','อ้อยสด','001',0.0,30.0,30.0,0.0,'2025-12-09 21:24:44','2025-12-09 21:24:47',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 14:24:44','2025-12-09 14:24:44',NULL);
INSERT INTO "weighing_records" VALUES(62,'6f8a57b7-989f-48f9-810f-b454947e5003','20251209005',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,30.0,30.0,0.0,'2025-12-09 21:35:13','2025-12-09 21:35:21',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 14:35:13','2025-12-09 14:35:13',NULL);
INSERT INTO "weighing_records" VALUES(63,'e4efc762-5d47-482e-891b-38e8f748f230','20251209006',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,0.0,30.0,30.0,'2025-12-09 21:35:51','2025-12-09 21:35:53',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 14:35:51','2025-12-09 14:35:51',NULL);
INSERT INTO "weighing_records" VALUES(64,'b8e937ef-d505-443b-9d7f-40b041e1f333','20251209007',2,'ยบบบบบ',NULL,'ยบ','อ้อยสด','001',0.0,0.0,30.0,30.0,'2025-12-09 21:51:07','2025-12-09 21:51:18',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 14:51:07','2025-12-09 14:51:07',NULL);
INSERT INTO "weighing_records" VALUES(65,'5afcffd1-590a-4dcf-a1dd-4fac87009236','20251209008',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,30.0,30.0,0.0,'2025-12-09 21:51:32','2025-12-09 21:51:35',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 14:51:32','2025-12-09 14:51:32',NULL);
INSERT INTO "weighing_records" VALUES(66,'2fb45f81-d68b-4ab0-b13c-3e73ca2ffa8a','20251209009',1,'ณรงค์กรณ์',NULL,'กท','อ้อยสด','001',0.0,30.0,30.0,0.0,'2025-12-09 22:04:26','2025-12-09 22:04:28',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 15:04:26','2025-12-09 15:04:26',NULL);
INSERT INTO "weighing_records" VALUES(67,'371a832d-c2d5-4fad-a517-a07527713cf2','20251209010',4,'ยนวบ',NULL,'ววว123','อ้อยสด','001',0.0,30.0,30.0,0.0,'2025-12-09 22:33:29','2025-12-09 22:33:43',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 15:33:29','2025-12-09 15:33:29',NULL);
INSERT INTO "weighing_records" VALUES(68,'65a0c515-1d6c-4d02-81e7-04eb54a00c3b','20251209011',9,'11',NULL,'111','อ้อยสด','001',0.0,30.0,30.0,0.0,'2025-12-09 22:58:09','2025-12-09 22:58:16',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 15:58:09','2025-12-09 15:58:09',NULL);
INSERT INTO "weighing_records" VALUES(69,'87a0b151-a0bb-44a7-b89b-3fd486f9eb8f','20251209012',9,'11',NULL,'111','อ้อยสด','001',0.0,30.0,30.0,0.0,'2025-12-09 22:59:03','2025-12-09 22:59:06',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 15:59:03','2025-12-09 15:59:03',NULL);
INSERT INTO "weighing_records" VALUES(70,'fb688753-cd64-4f02-883c-31fda97ef7dc','20251209013',2,'ยบบบบบ',NULL,'ยบ','อ้อยสด','001',0.0,30.0,30.0,0.0,'2025-12-09 23:01:18','2025-12-09 23:01:19',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 16:01:18','2025-12-09 16:01:18',NULL);
INSERT INTO "weighing_records" VALUES(71,'9d767e16-a8ce-4f44-8935-2dfd2b8defa1','20251209014',10,'อิศรา บัวนารถ',NULL,'2กย9309','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-09 23:22:17','2025-12-09 23:22:24',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 16:22:17','2025-12-09 16:22:17',NULL);
INSERT INTO "weighing_records" VALUES(72,'9d8c8494-3791-46d8-90f4-6c9fd90e045e','20251209015',10,'อิศรา บัวนารถ',NULL,'2กย9309','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-09 23:24:13','2025-12-09 23:24:14',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 16:24:13','2025-12-09 16:24:13',NULL);
INSERT INTO "weighing_records" VALUES(73,'df26563d-d892-4c9b-9975-c8031b762a92','20251209016',10,'อิศรา บัวนารถ',NULL,'2กย9309','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-09 23:29:33','2025-12-09 23:29:35',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 16:29:33','2025-12-09 16:29:33',NULL);
INSERT INTO "weighing_records" VALUES(74,'b5aa9bc7-a5dc-4d54-8d12-6a3500053687','20251209017',10,'อิศรา บัวนารถ',NULL,'2กย9309','อ้อยสด','001',0.0,1890.0,1940.0,50.0,'2025-12-09 23:47:30','2025-12-09 23:49:37',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 16:47:30','2025-12-09 16:47:30',NULL);
INSERT INTO "weighing_records" VALUES(75,'a62cfbfc-5a1e-4a98-b1fd-42320b888c71','20251210001',2,'ยบบบบบ',NULL,'ยบ','อ้อยสด','001',0.0,0.0,NULL,NULL,'2025-12-10 00:25:25',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-09 17:25:25','2025-12-09 17:25:25',NULL);
INSERT INTO "weighing_records" VALUES(76,'0321dca8-6154-48ef-82e2-cd9891d901dd','20251210002',2,'ยบบบบบ',NULL,'ยบ','อ้อยสด','001',0.0,0.0,NULL,NULL,'2025-12-10 00:25:31',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-09 17:25:31','2025-12-09 17:25:31',NULL);
INSERT INTO "weighing_records" VALUES(77,'50789c81-340c-44df-94af-e0036c574615','20251210003',2,'ยบบบบบ',NULL,'ยบ','อ้อยสด','001',0.0,0.0,NULL,NULL,'2025-12-10 00:25:33',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-09 17:25:33','2025-12-09 17:25:33',NULL);
INSERT INTO "weighing_records" VALUES(78,'71bf6c6e-def9-454f-b0b0-945e00dd13bf','20251210004',2,'ยบบบบบ',NULL,'ยบ','อ้อยสด','001',0.0,0.0,NULL,NULL,'2025-12-10 00:25:33',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-09 17:25:33','2025-12-09 17:25:33',NULL);
INSERT INTO "weighing_records" VALUES(79,'a3653fc0-3bb2-4c57-a873-6cbd5cd1e960','20251210005',2,'ยบบบบบ',NULL,'ยบ','อ้อยสด','001',0.0,0.0,NULL,NULL,'2025-12-10 00:25:34',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-09 17:25:34','2025-12-09 17:25:34',NULL);
INSERT INTO "weighing_records" VALUES(80,'2eddf298-ee50-4e48-af7c-6bd0750e4317','20251210006',2,'ยบบบบบ',NULL,'ยบ','อ้อยสด','001',0.0,0.0,NULL,NULL,'2025-12-10 00:25:35',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-09 17:25:35','2025-12-09 17:25:35',NULL);
INSERT INTO "weighing_records" VALUES(81,'ffb5dd97-4b8a-4dc3-99af-5888314f9174','20251210007',2,'ยบบบบบ',NULL,'ยบ','อ้อยสด','001',0.0,0.0,NULL,NULL,'2025-12-10 00:25:35',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-09 17:25:35','2025-12-09 17:25:35',NULL);
INSERT INTO "weighing_records" VALUES(82,'dc1c1317-b795-424a-829a-d79363683cde','20251210008',2,'ยบบบบบ',NULL,'ยบ','อ้อยสด','001',0.0,0.0,NULL,NULL,'2025-12-10 00:25:36',NULL,0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'weighing','not_synced',0,NULL,'2025-12-09 17:25:36','2025-12-09 17:25:36',NULL);
INSERT INTO "weighing_records" VALUES(83,'24f2db86-56d7-4773-8119-302a491aec96','20251210009',4,'ยนวบ',NULL,'ววว123','อ้อยสด','001',0.0,0.0,30.0,30.0,'2025-12-10 00:25:45','2025-12-10 00:26:20',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 17:25:45','2025-12-09 17:25:45',NULL);
INSERT INTO "weighing_records" VALUES(84,'76b92b2b-929a-4dac-b61b-0c033eee8294','20251210010',10,'อิศรา บัวนารถ',NULL,'2กย9309','อ้อยสด','001',0.0,30.0,80.0,50.0,'2025-12-10 00:39:41','2025-12-10 00:40:02',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 17:39:41','2025-12-09 17:39:41',NULL);
INSERT INTO "weighing_records" VALUES(85,'027f5aa1-3edf-4f0f-bc18-abfcb51a6a37','20251210011',10,'อิศรา บัวนารถ',NULL,'2กย9309','อ้อยสด','001',0.0,30.0,80.0,50.0,'2025-12-10 00:59:31','2025-12-10 00:59:45',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 17:59:31','2025-12-09 17:59:31',NULL);
INSERT INTO "weighing_records" VALUES(86,'af410f6f-6a1b-4d0e-8ca2-b410f02c2b0c','20251210012',10,'อิศรา บัวนารถ',NULL,'2กย9309','อ้อยสด','001',0.0,30.0,80.0,50.0,'2025-12-10 01:02:02','2025-12-10 01:02:13',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 18:02:02','2025-12-09 18:02:02',NULL);
INSERT INTO "weighing_records" VALUES(87,'744c4fa3-aea4-4928-80e4-7dcb571b4c84','20251210013',10,'อิศรา บัวนารถ',NULL,'2กย9309','อ้อยสด','001',0.0,30.0,110.0,80.0,'2025-12-10 01:04:25','2025-12-10 01:04:45',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-09 18:04:25','2025-12-09 18:04:25',NULL);
CREATE INDEX idx_weighing_license ON weighing_records(license_plate);
CREATE INDEX idx_weighing_ticket ON weighing_records(ticket_no);
CREATE INDEX idx_weighing_status ON weighing_records(status);
CREATE INDEX idx_weighing_created ON weighing_records(created_at);
CREATE INDEX idx_farmers_code ON farmers(farmer_code);
CREATE INDEX idx_farmer_vehicles_plate ON farmer_vehicles(license_plate);
DELETE FROM "sqlite_sequence";
INSERT INTO "sqlite_sequence" VALUES('products',3);
INSERT INTO "sqlite_sequence" VALUES('farmers',11);
INSERT INTO "sqlite_sequence" VALUES('farmer_vehicles',11);
INSERT INTO "sqlite_sequence" VALUES('weighing_records',87);
COMMIT;
