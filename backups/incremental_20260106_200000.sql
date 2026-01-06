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
INSERT INTO "farmer_vehicles" VALUES(12,12,'87878',1,'2025-12-09 23:13:30');
INSERT INTO "farmer_vehicles" VALUES(13,13,'2443434',1,'2025-12-10 00:56:36');
INSERT INTO "farmer_vehicles" VALUES(14,14,'2กย9310',1,'2025-12-10 11:21:39');
INSERT INTO "farmer_vehicles" VALUES(15,15,'HGF',1,'2025-12-10 13:52:08');
INSERT INTO "farmer_vehicles" VALUES(16,16,'บน.1168',1,'2025-12-11 06:57:35');
INSERT INTO "farmer_vehicles" VALUES(17,17,'มข.7812',1,'2025-12-11 08:43:28');
INSERT INTO "farmer_vehicles" VALUES(18,18,'บม.8673',1,'2025-12-11 09:26:31');
INSERT INTO "farmer_vehicles" VALUES(19,19,'1128',1,'2025-12-11 09:27:43');
INSERT INTO "farmer_vehicles" VALUES(20,20,'83--5601',1,'2025-12-12 03:17:21');
INSERT INTO "farmer_vehicles" VALUES(21,21,'บน1168',1,'2025-12-12 09:39:08');
INSERT INTO "farmer_vehicles" VALUES(22,22,'ฒก4116',1,'2025-12-13 10:13:23');
INSERT INTO "farmer_vehicles" VALUES(23,23,'ณบ-9925',1,'2025-12-15 09:53:14');
INSERT INTO "farmer_vehicles" VALUES(24,24,'มข-7812',1,'2025-12-16 05:04:27');
INSERT INTO "farmer_vehicles" VALUES(25,25,'ฆฃ-7002',1,'2025-12-16 08:24:42');
INSERT INTO "farmer_vehicles" VALUES(26,26,'ฆฅ 3477',1,'2025-12-16 10:04:11');
INSERT INTO "farmer_vehicles" VALUES(27,27,'80-9281',1,'2025-12-17 02:52:56');
INSERT INTO "farmer_vehicles" VALUES(28,28,'บท-6130',1,'2025-12-17 07:05:11');
INSERT INTO "farmer_vehicles" VALUES(29,29,'มฃ-7812',1,'2025-12-17 10:49:44');
INSERT INTO "farmer_vehicles" VALUES(30,30,'มก-7958',1,'2025-12-18 03:20:34');
INSERT INTO "farmer_vehicles" VALUES(31,31,'ฆข-2421',1,'2025-12-18 09:55:43');
INSERT INTO "farmer_vehicles" VALUES(32,32,'ฆค-4408',1,'2025-12-18 10:13:37');
INSERT INTO "farmer_vehicles" VALUES(33,33,'ฆฃ-7812',1,'2025-12-18 10:44:47');
INSERT INTO "farmer_vehicles" VALUES(34,34,'82-5174',1,'2025-12-19 05:41:14');
INSERT INTO "farmer_vehicles" VALUES(35,35,'ฆข-7812',1,'2025-12-19 06:39:28');
INSERT INTO "farmer_vehicles" VALUES(36,36,'3ฒผ-2782',1,'2025-12-19 07:51:28');
INSERT INTO "farmer_vehicles" VALUES(37,37,'82-3858',1,'2025-12-19 10:08:20');
INSERT INTO "farmer_vehicles" VALUES(38,38,'ฆข-8712',1,'2025-12-19 10:55:18');
INSERT INTO "farmer_vehicles" VALUES(39,39,'ฆข-7002',1,'2025-12-19 11:10:19');
INSERT INTO "farmer_vehicles" VALUES(40,40,'ฆค-1153',1,'2025-12-20 08:22:22');
INSERT INTO "farmer_vehicles" VALUES(41,41,'ฆค-3054',1,'2025-12-20 09:58:51');
INSERT INTO "farmer_vehicles" VALUES(42,42,'ตฆ-489',1,'2025-12-22 04:17:53');
INSERT INTO "farmer_vehicles" VALUES(43,43,'700-6444',1,'2025-12-23 04:40:02');
INSERT INTO "farmer_vehicles" VALUES(44,44,'8065',1,'2025-12-23 05:16:33');
INSERT INTO "farmer_vehicles" VALUES(45,45,'81-1515',1,'2025-12-23 08:51:10');
INSERT INTO "farmer_vehicles" VALUES(46,46,'ฆง-1556',1,'2025-12-24 05:37:58');
INSERT INTO "farmer_vehicles" VALUES(47,47,'ฆก-5399',1,'2025-12-24 09:50:19');
INSERT INTO "farmer_vehicles" VALUES(48,48,'ฆก-3623',1,'2025-12-24 10:49:06');
INSERT INTO "farmer_vehicles" VALUES(49,49,'84-3867',1,'2025-12-25 02:47:38');
INSERT INTO "farmer_vehicles" VALUES(50,50,'ตง-544',1,'2025-12-25 04:08:13');
INSERT INTO "farmer_vehicles" VALUES(51,51,'84-2206',1,'2026-01-03 09:41:32');
INSERT INTO "farmer_vehicles" VALUES(52,52,'393',1,'2026-01-03 11:44:54');
INSERT INTO "farmer_vehicles" VALUES(53,53,'บท-1403',1,'2026-01-04 04:35:21');
INSERT INTO "farmer_vehicles" VALUES(54,54,'83-8486',1,'2026-01-04 05:18:23');
INSERT INTO "farmer_vehicles" VALUES(55,55,'ฮ-5634',1,'2026-01-04 06:00:14');
INSERT INTO "farmer_vehicles" VALUES(56,56,'ฆข-3010',1,'2026-01-04 07:49:02');
INSERT INTO "farmer_vehicles" VALUES(57,57,'83-1519',1,'2026-01-04 09:31:03');
INSERT INTO "farmer_vehicles" VALUES(58,58,'กท-423',1,'2026-01-04 10:45:04');
INSERT INTO "farmer_vehicles" VALUES(59,59,'ฆข-8355',1,'2026-01-04 10:46:27');
INSERT INTO "farmer_vehicles" VALUES(60,60,'ฆข-6776',1,'2026-01-05 02:57:12');
INSERT INTO "farmer_vehicles" VALUES(61,61,'ฆฃ-6776',1,'2026-01-05 06:37:00');
INSERT INTO "farmer_vehicles" VALUES(62,62,'5811',1,'2026-01-05 07:49:07');
INSERT INTO "farmer_vehicles" VALUES(63,63,'5680',1,'2026-01-05 08:06:11');
INSERT INTO "farmer_vehicles" VALUES(64,64,'บท-4403',1,'2026-01-05 08:51:15');
INSERT INTO "farmer_vehicles" VALUES(65,65,'ฮ-5643',1,'2026-01-05 10:52:10');
INSERT INTO "farmer_vehicles" VALUES(66,66,'ฆข-7241',1,'2026-01-06 07:00:23');
INSERT INTO "farmer_vehicles" VALUES(67,67,'ฮ-5680',1,'2026-01-06 07:28:10');
INSERT INTO "farmer_vehicles" VALUES(68,68,'91-0529',1,'2026-01-06 09:04:29');
INSERT INTO "farmer_vehicles" VALUES(69,69,'ฮ-4601',1,'2026-01-06 09:42:29');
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
INSERT INTO "farmers" VALUES(12,NULL,'8888','12346',NULL,NULL,'87878','2025-12-09 23:13:30','2025-12-09 23:13:30','2025-12-09 23:13:30');
INSERT INTO "farmers" VALUES(13,NULL,'24533','5275272',NULL,NULL,'2443434','2025-12-10 00:56:36','2025-12-10 00:56:36','2025-12-10 00:56:36');
INSERT INTO "farmers" VALUES(14,NULL,'test','00000000',NULL,NULL,'2กย9310','2025-12-10 11:21:39','2025-12-10 11:21:39','2025-12-10 11:21:39');
INSERT INTO "farmers" VALUES(15,NULL,'saaa','0000000',NULL,NULL,'HGF','2025-12-10 13:52:08','2025-12-10 13:52:08','2025-12-10 13:52:08');
INSERT INTO "farmers" VALUES(16,NULL,'สมพงษ์ อาบสุวรรณ์','-',NULL,NULL,'บน.1168','2025-12-11 06:57:35','2025-12-11 06:57:35','2025-12-11 13:57:35');
INSERT INTO "farmers" VALUES(17,NULL,'บุญเกิด จันภูงา','-',NULL,NULL,'มข.7812','2025-12-11 08:43:28','2025-12-11 08:43:28','2025-12-11 15:43:28');
INSERT INTO "farmers" VALUES(18,NULL,'-','-',NULL,NULL,'บม.8673','2025-12-11 09:26:31','2025-12-11 09:26:31','2025-12-11 16:26:31');
INSERT INTO "farmers" VALUES(19,NULL,'-','-',NULL,NULL,'1128','2025-12-11 09:27:43','2025-12-11 09:27:43','2025-12-11 16:27:43');
INSERT INTO "farmers" VALUES(20,NULL,'หมาย','-',NULL,NULL,'83--5601','2025-12-12 03:17:21','2025-12-12 03:17:21','2025-12-12 10:17:21');
INSERT INTO "farmers" VALUES(21,NULL,'สมพงษ์ อาบสุวรรณ์','-',NULL,NULL,'บน1168','2025-12-12 09:39:08','2025-12-12 09:39:08','2025-12-12 16:39:08');
INSERT INTO "farmers" VALUES(22,NULL,'-','-',NULL,NULL,'ฒก4116','2025-12-13 10:13:23','2025-12-13 10:13:23','2025-12-13 17:13:23');
INSERT INTO "farmers" VALUES(23,NULL,'พร','081-9604750',NULL,NULL,'ณบ-9925','2025-12-15 09:53:14','2025-12-15 09:53:14','2025-12-15 16:53:14');
INSERT INTO "farmers" VALUES(24,NULL,'บุญเกิด  จันภูง',NULL,NULL,NULL,'มข-7812','2025-12-16 05:04:27','2025-12-16 05:04:27','2025-12-16 12:04:27');
INSERT INTO "farmers" VALUES(25,NULL,'สุพ๊  ผ่อนจัตุรัส',NULL,NULL,NULL,'ฆฃ-7002','2025-12-16 08:24:42','2025-12-16 08:24:42','2025-12-16 15:24:42');
INSERT INTO "farmers" VALUES(26,NULL,'เตี้ย',NULL,NULL,NULL,'ฆฅ 3477','2025-12-16 10:04:11','2025-12-16 10:04:11','2025-12-16 17:04:11');
INSERT INTO "farmers" VALUES(27,NULL,'โต้้',NULL,NULL,NULL,'80-9281','2025-12-17 02:52:56','2025-12-17 02:52:56','2025-12-17 09:52:56');
INSERT INTO "farmers" VALUES(28,NULL,'ชมพู่','082-3740442',NULL,NULL,'บท-6130','2025-12-17 07:05:11','2025-12-17 07:05:11','2025-12-17 14:05:11');
INSERT INTO "farmers" VALUES(29,NULL,'บุญเกฺิด จันภูงา',NULL,NULL,NULL,'มฃ-7812','2025-12-17 10:49:44','2025-12-17 10:49:44','2025-12-17 17:49:44');
INSERT INTO "farmers" VALUES(30,NULL,'ลม',NULL,NULL,NULL,'มก-7958','2025-12-18 03:20:34','2025-12-18 03:20:34','2025-12-18 10:20:34');
INSERT INTO "farmers" VALUES(31,NULL,'ม่่วน','0895790350',NULL,NULL,'ฆข-2421','2025-12-18 09:55:43','2025-12-18 09:55:43','2025-12-18 16:55:43');
INSERT INTO "farmers" VALUES(32,NULL,'โชค','082-1910270',NULL,NULL,'ฆค-4408','2025-12-18 10:13:37','2025-12-18 10:13:37','2025-12-18 17:13:37');
INSERT INTO "farmers" VALUES(33,NULL,'บุญเกิด  จันภูงา',NULL,NULL,NULL,'ฆฃ-7812','2025-12-18 10:44:47','2025-12-18 10:44:47','2025-12-18 17:44:47');
INSERT INTO "farmers" VALUES(34,NULL,'เรน',NULL,NULL,NULL,'82-5174','2025-12-19 05:41:14','2025-12-19 05:41:14','2025-12-19 12:41:14');
INSERT INTO "farmers" VALUES(35,NULL,'บุญเกิด  จันภูงา',NULL,NULL,NULL,'ฆข-7812','2025-12-19 06:39:28','2025-12-19 06:39:28','2025-12-19 13:39:28');
INSERT INTO "farmers" VALUES(36,NULL,'บาส',NULL,NULL,NULL,'3ฒผ-2782','2025-12-19 07:51:28','2025-12-19 07:51:28','2025-12-19 14:51:28');
INSERT INTO "farmers" VALUES(37,NULL,'สนอง',NULL,NULL,NULL,'82-3858','2025-12-19 10:08:20','2025-12-19 10:08:20','2025-12-19 17:08:20');
INSERT INTO "farmers" VALUES(38,NULL,'บุญเกิด  จันภูงา',NULL,NULL,NULL,'ฆข-8712','2025-12-19 10:55:18','2025-12-19 10:55:18','2025-12-19 17:55:18');
INSERT INTO "farmers" VALUES(39,NULL,'สุพ๊  ผ่อนจัตุรัส',NULL,NULL,NULL,'ฆข-7002','2025-12-19 11:10:19','2025-12-19 11:10:19','2025-12-19 18:10:19');
INSERT INTO "farmers" VALUES(40,NULL,'ยัน',NULL,NULL,NULL,'ฆค-1153','2025-12-20 08:22:22','2025-12-20 08:22:22','2025-12-20 15:22:22');
INSERT INTO "farmers" VALUES(41,NULL,'พินิจ',NULL,NULL,NULL,'ฆค-3054','2025-12-20 09:58:51','2025-12-20 09:58:51','2025-12-20 16:58:51');
INSERT INTO "farmers" VALUES(42,NULL,'เสน่ห์','088-6209030',NULL,NULL,'ตฆ-489','2025-12-22 04:17:53','2025-12-22 04:17:53','2025-12-22 11:17:53');
INSERT INTO "farmers" VALUES(43,NULL,'ไก่',NULL,NULL,NULL,'700-6444','2025-12-23 04:40:02','2025-12-23 04:40:02','2025-12-23 11:40:02');
INSERT INTO "farmers" VALUES(44,NULL,'แบ๊ง',NULL,NULL,NULL,'8065','2025-12-23 05:16:33','2025-12-23 05:16:33','2025-12-23 12:16:33');
INSERT INTO "farmers" VALUES(45,NULL,'นาย',NULL,NULL,NULL,'81-1515','2025-12-23 08:51:10','2025-12-23 08:51:10','2025-12-23 15:51:10');
INSERT INTO "farmers" VALUES(46,NULL,'ยุวนันท์',NULL,NULL,NULL,'ฆง-1556','2025-12-24 05:37:58','2025-12-24 05:37:58','2025-12-24 12:37:58');
INSERT INTO "farmers" VALUES(47,NULL,'ทองแดง',NULL,NULL,NULL,'ฆก-5399','2025-12-24 09:50:19','2025-12-24 09:50:19','2025-12-24 16:50:19');
INSERT INTO "farmers" VALUES(48,NULL,'ประคอง',NULL,NULL,NULL,'ฆก-3623','2025-12-24 10:49:06','2025-12-24 10:49:06','2025-12-24 17:49:06');
INSERT INTO "farmers" VALUES(49,NULL,'แมน',NULL,NULL,NULL,'84-3867','2025-12-25 02:47:38','2025-12-25 02:47:38','2025-12-25 09:47:38');
INSERT INTO "farmers" VALUES(50,NULL,'นง',NULL,NULL,NULL,'ตง-544','2025-12-25 04:08:13','2025-12-25 04:08:13','2025-12-25 11:08:13');
INSERT INTO "farmers" VALUES(51,NULL,'โย',NULL,NULL,NULL,'84-2206','2026-01-03 09:41:32','2026-01-03 09:41:32','2026-01-03 16:41:32');
INSERT INTO "farmers" VALUES(52,NULL,'ล้วน',NULL,NULL,NULL,'393','2026-01-03 11:44:54','2026-01-03 11:44:54','2026-01-03 18:44:54');
INSERT INTO "farmers" VALUES(53,NULL,'เนา',NULL,NULL,NULL,'บท-1403','2026-01-04 04:35:21','2026-01-04 04:35:21','2026-01-04 11:35:21');
INSERT INTO "farmers" VALUES(54,NULL,'เท่ห์',NULL,NULL,NULL,'83-8486','2026-01-04 05:18:23','2026-01-04 05:18:23','2026-01-04 12:18:23');
INSERT INTO "farmers" VALUES(55,NULL,'จำลอง',NULL,NULL,NULL,'ฮ-5634','2026-01-04 06:00:14','2026-01-04 06:00:14','2026-01-04 13:00:14');
INSERT INTO "farmers" VALUES(56,NULL,'แมว',NULL,NULL,NULL,'ฆข-3010','2026-01-04 07:49:02','2026-01-04 07:49:02','2026-01-04 14:49:02');
INSERT INTO "farmers" VALUES(57,NULL,'แดง',NULL,NULL,NULL,'83-1519','2026-01-04 09:31:03','2026-01-04 09:31:03','2026-01-04 16:31:03');
INSERT INTO "farmers" VALUES(58,NULL,'ภัทร',NULL,NULL,NULL,'กท-423','2026-01-04 10:45:04','2026-01-04 10:45:04','2026-01-04 17:45:04');
INSERT INTO "farmers" VALUES(59,NULL,'น้อย',NULL,NULL,NULL,'ฆข-8355','2026-01-04 10:46:27','2026-01-04 10:46:27','2026-01-04 17:46:27');
INSERT INTO "farmers" VALUES(60,NULL,'ตานง',NULL,NULL,NULL,'ฆข-6776','2026-01-05 02:57:12','2026-01-05 02:57:12','2026-01-05 09:57:12');
INSERT INTO "farmers" VALUES(61,NULL,'นง',NULL,NULL,NULL,'ฆฃ-6776','2026-01-05 06:37:00','2026-01-05 06:37:00','2026-01-05 13:37:00');
INSERT INTO "farmers" VALUES(62,NULL,'ประนอม',NULL,NULL,NULL,'5811','2026-01-05 07:49:07','2026-01-05 07:49:07','2026-01-05 14:49:07');
INSERT INTO "farmers" VALUES(63,NULL,'เทียม',NULL,NULL,NULL,'5680','2026-01-05 08:06:11','2026-01-05 08:06:11','2026-01-05 15:06:11');
INSERT INTO "farmers" VALUES(64,NULL,'เนา',NULL,NULL,NULL,'บท-4403','2026-01-05 08:51:15','2026-01-05 08:51:15','2026-01-05 15:51:15');
INSERT INTO "farmers" VALUES(65,NULL,'ลอง',NULL,NULL,NULL,'ฮ-5643','2026-01-05 10:52:10','2026-01-05 10:52:10','2026-01-05 17:52:10');
INSERT INTO "farmers" VALUES(66,NULL,'เดช',NULL,NULL,NULL,'ฆข-7241','2026-01-06 07:00:23','2026-01-06 07:00:23','2026-01-06 14:00:23');
INSERT INTO "farmers" VALUES(67,NULL,'น้อย',NULL,NULL,NULL,'ฮ-5680','2026-01-06 07:28:10','2026-01-06 07:28:10','2026-01-06 14:28:10');
INSERT INTO "farmers" VALUES(68,NULL,'เจ',NULL,NULL,NULL,'91-0529','2026-01-06 09:04:29','2026-01-06 09:04:29','2026-01-06 16:04:29');
INSERT INTO "farmers" VALUES(69,NULL,'ตาลิ่ม',NULL,NULL,NULL,'ฮ-4601','2026-01-06 09:42:29','2026-01-06 09:42:29','2026-01-06 16:42:29');
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_code TEXT UNIQUE NOT NULL,      -- รหัสสินค้า (001, 002, ...)
    name TEXT NOT NULL,                     -- ชื่อสินค้า (อ้อยสด, อ้อยไฟไหม้, ...)
    price_per_kg REAL DEFAULT 0.0,          -- ราคาต่อกิโลกรัม
    is_active INTEGER DEFAULT 1,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
INSERT INTO "products" VALUES(1,'001','อ้อยสด',0.82,1,'2025-12-07 13:51:57');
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
INSERT INTO "settings" VALUES('last_ticket_date','20260106','2026-01-06 18:05:43');
INSERT INTO "settings" VALUES('last_ticket_seq','20','2026-01-06 18:05:43');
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
INSERT INTO "weighing_records" VALUES(118,'3eb893c2-27fc-4557-a8de-d1ea0cebf770','20251210044',1,'ณรงค์กรณ์',NULL,'กท','อ้อยสด','001',0.0,40.0,90.0,50.0,'2025-12-10 08:10:38','2025-12-10 08:24:08',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 01:10:38','2025-12-10 01:10:38',NULL);
INSERT INTO "weighing_records" VALUES(119,'2681e5d6-2560-4f40-9a4c-328d9a93fa1d','20251210045',6,'9999',NULL,'ขก-9999','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-10 11:31:38','2025-12-10 11:31:46',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 04:31:38','2025-12-10 04:31:38',NULL);
INSERT INTO "weighing_records" VALUES(120,'02433692-5a6b-460b-950f-7c8473a6d5f1','20251210046',8,'ยนวบ',NULL,'1กว-8888','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-10 13:21:04','2025-12-10 14:13:19',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 06:21:04','2025-12-10 06:21:04',NULL);
INSERT INTO "weighing_records" VALUES(121,'e3642042-2df9-47ac-8de9-5b0314b81ed9','20251210047',3,'asdfas',NULL,'กข-1234','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-10 14:23:32','2025-12-10 14:23:39',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 07:23:32','2025-12-10 07:23:32',NULL);
INSERT INTO "weighing_records" VALUES(122,'4eebf047-f3c0-4e65-bc2b-61974b02204d','20251210048',14,'test',NULL,'2กย9310','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-10 18:21:49','2025-12-10 18:21:58',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 11:21:49','2025-12-10 11:21:49',NULL);
INSERT INTO "weighing_records" VALUES(123,'ce7f44d3-449a-4de8-af3b-13e7e7a3d1dc','20251210049',10,'อิศรา บัวนารถ',NULL,'2กย9309','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-10 18:23:29','2025-12-10 18:23:59',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 11:23:29','2025-12-10 11:23:29',NULL);
INSERT INTO "weighing_records" VALUES(124,'7b5a12a4-d57c-4ad7-81a5-fc5b8fe512ec','20251210050',3,'asdfas',NULL,'1','อ้อยสด','001',0.0,0.0,10833.0,10833.0,'2025-12-10 18:23:44','2025-12-10 19:59:16',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 11:23:44','2025-12-10 11:23:44',NULL);
INSERT INTO "weighing_records" VALUES(125,'f46018c4-8b73-464c-bc0a-48a314740285','20251210051',11,'อิศรา',NULL,'5555','อ้อยสด','001',0.0,0.0,6869.0,6869.0,'2025-12-10 18:25:10','2025-12-10 20:29:40',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 11:25:10','2025-12-10 11:25:10',NULL);
INSERT INTO "weighing_records" VALUES(126,'de56a3b2-c466-4c46-a943-de17f34c1395','20251210052',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,23406.0,0.0,23406.0,'2025-12-10 20:01:08','2025-12-10 20:02:11',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 13:01:08','2025-12-10 13:01:08',NULL);
INSERT INTO "weighing_records" VALUES(127,'8ed8107d-e004-4738-a668-4d5b975fd00f','20251210053',10,'อิศรา บัวนารถ',NULL,'2กย','อ้อยสด','001',0.0,15746.0,34867.0,19121.0,'2025-12-10 20:28:11','2025-12-10 20:31:49',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 13:28:11','2025-12-10 13:28:11',NULL);
INSERT INTO "weighing_records" VALUES(128,'b1386fec-026e-42ce-b2a4-46f6ab1a1b32','20251210054',15,'saaa',NULL,'HGF','อ้อยสด','001',0.0,31908.0,0.0,31908.0,'2025-12-10 20:52:27','2025-12-11 10:29:25',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 13:52:27','2025-12-10 13:52:27',NULL);
INSERT INTO "weighing_records" VALUES(129,'4afc3a0e-5ead-407a-b460-2407ab290b83','20251210055',5,'บททททท',NULL,'บท-5678','อ้อยสด','001',0.0,14971.0,24830.0,9859.0,'2025-12-10 20:53:13','2025-12-10 20:53:45',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 13:53:13','2025-12-10 13:53:13',NULL);
INSERT INTO "weighing_records" VALUES(130,'669183fc-745c-47f8-9807-aa874fe220fb','20251210056',5,'บททททท',NULL,'บท-5678','อ้อยสด','001',0.0,24830.0,13383.0,11447.0,'2025-12-10 20:54:40','2025-12-11 00:28:13',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 13:54:40','2025-12-10 13:54:40',NULL);
INSERT INTO "weighing_records" VALUES(131,'01e5e65f-2f3f-40cf-a621-eeeaba49327d','20251210057',8,'ยนวบ',NULL,'1กว-8888','อ้อยสด','001',0.0,24830.0,18224.0,6606.0,'2025-12-10 20:54:47','2025-12-10 20:56:54',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 13:54:47','2025-12-10 13:54:47',NULL);
INSERT INTO "weighing_records" VALUES(132,'396c5a21-a504-4dcd-8423-ef202563a527','20251210058',6,'9999',NULL,'ขก-9999','อ้อยสด','001',0.0,24830.0,33163.0,8333.0,'2025-12-10 20:55:08','2025-12-10 20:56:03',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 13:55:08','2025-12-10 13:55:08',NULL);
INSERT INTO "weighing_records" VALUES(133,'6ac53b19-4580-4af0-ac83-0e4c5d232904','20251210059',3,'asdfas',NULL,'กข-1234','อ้อยสด','001',0.0,33163.0,0.0,33163.0,'2025-12-10 20:55:19','2025-12-10 20:58:22',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 13:55:19','2025-12-10 13:55:19',NULL);
INSERT INTO "weighing_records" VALUES(134,'25c45e3e-0bf7-4996-a317-4d627648de11','20251211001',1,'ณรงค์กรณ์',NULL,'5','อ้อยสด','001',0.0,0.0,9806.0,9806.0,'2025-12-11 00:44:30','2025-12-11 00:55:50',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 17:44:30','2025-12-10 17:44:30',NULL);
INSERT INTO "weighing_records" VALUES(135,'615e025f-71a0-42a0-bb4a-64b2848385dd','20251211002',10,'อิศรา บัวนารถ',NULL,'2กย','อ้อยสด','001',0.0,0.0,23556.0,23556.0,'2025-12-11 01:03:39','2025-12-11 01:04:03',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 18:03:39','2025-12-10 18:03:39',NULL);
INSERT INTO "weighing_records" VALUES(136,'2086a15f-6446-4a6b-aad1-2c276453d687','20251211003',11,'อิศรา',NULL,'555','อ้อยสด','001',0.0,14497.0,0.0,14497.0,'2025-12-11 01:43:40','2025-12-11 10:29:53',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 18:43:40','2025-12-10 18:43:40',NULL);
INSERT INTO "weighing_records" VALUES(137,'f0accd45-dbe8-47ea-b598-f504088b77ad','20251211004',1,'ณรงค์กรณ์',NULL,'2','อ้อยสด','001',0.0,5366.0,19434.0,14068.0,'2025-12-11 01:44:53','2025-12-11 01:47:37',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 18:44:53','2025-12-10 18:44:53',NULL);
INSERT INTO "weighing_records" VALUES(138,'bde61b0f-dd7a-412b-869c-da3719e5287e','20251211005',5,'บททททท',NULL,'บท-5678','อ้อยสด','001',0.0,19224.0,0.0,19224.0,'2025-12-11 01:57:03','2025-12-11 01:58:19',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-10 18:57:03','2025-12-10 18:57:03',NULL);
INSERT INTO "weighing_records" VALUES(139,'eb032c20-893a-41b2-8f9b-85a87ecf621a','20251211006',6,'9999',NULL,'ขก-9999','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-11 13:55:55','2025-12-11 13:56:08',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-11 06:55:55','2025-12-11 06:55:55',NULL);
INSERT INTO "weighing_records" VALUES(140,'d98f4793-cea9-4e6b-a708-228bd90ef524','20251211007',16,'-',NULL,'บน.1168','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-11 13:57:37','2025-12-11 13:57:40',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-11 06:57:37','2025-12-11 06:57:37',NULL);
INSERT INTO "weighing_records" VALUES(141,'bf3bffa1-efb7-4eb3-9230-166714ca995f','20251211008',16,'-',NULL,'บน.1168','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-11 13:58:13','2025-12-11 13:58:20',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-11 06:58:13','2025-12-11 06:58:13',NULL);
INSERT INTO "weighing_records" VALUES(142,'fdc8116b-598e-4ac0-b031-90301b52c234','20251211009',17,'-',NULL,'มข.7812','อ้อยสด','001',0.0,3320.0,1710.0,1610.0,'2025-12-11 15:43:49','2025-12-11 15:49:39',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-11 08:43:49','2025-12-11 08:43:49',NULL);
INSERT INTO "weighing_records" VALUES(143,'f0d5da74-f82e-4fdb-be2d-daea9abf5c7a','20251211010',18,'-',NULL,'บม.8673','อ้อยสด','001',0.0,60.0,0.0,60.0,'2025-12-11 16:26:36','2025-12-11 16:26:46',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-11 09:26:36','2025-12-11 09:26:36',NULL);
INSERT INTO "weighing_records" VALUES(144,'56e3f3b6-2064-41e5-88eb-ff5ff0a0ddb9','20251211011',19,'-',NULL,'1128','อ้อยสด','001',0.0,60.0,60.0,0.0,'2025-12-11 16:27:45','2025-12-11 16:27:48',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-11 09:27:45','2025-12-11 09:27:45',NULL);
INSERT INTO "weighing_records" VALUES(145,'d63aa6ee-e9f3-458c-9adb-eef6acfe5eab','20251211012',3,'asdfas',NULL,'1234','อ้อยสด','001',0.0,110.0,0.0,110.0,'2025-12-11 16:31:55','2025-12-11 16:32:22',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-11 09:31:55','2025-12-11 09:31:55',NULL);
INSERT INTO "weighing_records" VALUES(146,'d0a57ee1-3f2d-4203-87c3-7a39139fd985','20251211013',16,'-',NULL,'บน.1168','อ้อยสด','001',0.0,3400.0,1570.0,1830.0,'2025-12-11 16:36:20','2025-12-11 16:42:55',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-11 09:36:20','2025-12-11 09:36:20',NULL);
INSERT INTO "weighing_records" VALUES(147,'8e2d1a51-60ca-46c3-b8cb-615acf5d4164','20251212001',17,'-',NULL,'มข.7812','อ้อยสด','001',0.0,3210.0,1710.0,1500.0,'2025-12-12 09:38:22','2025-12-12 09:45:51',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-12 02:38:22','2025-12-12 02:38:22',NULL);
INSERT INTO "weighing_records" VALUES(148,'716dfd7e-34aa-47ab-9ba7-cf408093d73c','20251212002',20,'หมาย',NULL,'83--5601','อ้อยสด','001',0.0,4740.0,17890.0,13150.0,'2025-12-12 10:17:26','2025-12-12 11:52:21',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-12 03:17:26','2025-12-12 03:17:26',NULL);
INSERT INTO "weighing_records" VALUES(149,'df79f377-593a-4fff-922a-dd862da699a9','20251212003',20,'หมาย',NULL,'83--5601','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-12 12:25:34','2025-12-12 12:28:23',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-12 05:25:34','2025-12-12 05:25:34',NULL);
INSERT INTO "weighing_records" VALUES(150,'5bffcb42-2978-4234-99e1-18d836121062','20251212004',17,'-',NULL,'มข.7812','อ้อยสด','001',0.0,0.0,3260.0,3260.0,'2025-12-12 16:34:57','2025-12-12 16:37:58',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-12 09:34:57','2025-12-12 09:34:57',NULL);
INSERT INTO "weighing_records" VALUES(151,'0ca791ed-5f74-4adc-92bc-f965bce69fa4','20251212005',17,'-',NULL,'มข.7812','อ้อยสด','001',0.0,3260.0,1710.0,1550.0,'2025-12-12 16:38:40','2025-12-12 16:43:29',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-12 09:38:40','2025-12-12 09:38:40',NULL);
INSERT INTO "weighing_records" VALUES(152,'47c42a95-015d-48bf-889e-4e9f9207c3b3','20251212006',21,'-',NULL,'บน1168','อ้อยสด','001',0.0,3350.0,15.0,3335.0,'2025-12-12 16:39:29','2025-12-12 16:45:55',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-12 09:39:29','2025-12-12 09:39:29',NULL);
INSERT INTO "weighing_records" VALUES(153,'e36ffcb0-a08e-4aa8-8c5b-c6ff034b4c8d','20251213001',17,'-',NULL,'มข.7812','อ้อยสด','001',0.0,2970.0,1710.0,1260.0,'2025-12-13 11:49:17','2025-12-13 11:54:15',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-13 04:49:17','2025-12-13 04:49:17',NULL);
INSERT INTO "weighing_records" VALUES(154,'e0b33f20-404a-4962-bd08-80e366db96d2','20251213002',21,'-',NULL,'บน1168','อ้อยสด','001',0.0,3200.0,1560.0,1640.0,'2025-12-13 13:51:29','2025-12-13 13:55:51',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-13 06:51:29','2025-12-13 06:51:29',NULL);
INSERT INTO "weighing_records" VALUES(155,'e1ac9510-fea2-465c-a9e0-1587cccc062e','20251213003',17,'-',NULL,'มข.7812','อ้อยสด','001',0.0,3140.0,171.0,2969.0,'2025-12-13 16:39:59','2025-12-13 16:45:48',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-13 09:39:59','2025-12-13 09:39:59',NULL);
INSERT INTO "weighing_records" VALUES(156,'ac75b684-6d65-4d4e-b7f5-0e05680a05c2','20251213004',17,'-',NULL,'มข.7812','อ้อยสด','001',0.0,60.0,60.0,0.0,'2025-12-13 17:07:34','2025-12-13 17:07:37',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-13 10:07:34','2025-12-13 10:07:34',NULL);
INSERT INTO "weighing_records" VALUES(157,'e667d06e-70d4-4bbf-8e11-4689bf6a42a6','20251213005',22,'-',NULL,'ฒก4116','อ้อยสด','001',0.0,1720.0,1720.0,0.0,'2025-12-13 17:13:26','2025-12-13 17:13:36',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-13 10:13:26','2025-12-13 10:13:26',NULL);
INSERT INTO "weighing_records" VALUES(158,'8a18ed76-247b-4e8e-84ef-107d3e990b86','20251213006',21,'-',NULL,'บน1168','อ้อยสด','001',0.0,530.0,1570.0,1040.0,'2025-12-13 18:00:32','2025-12-13 18:05:26',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-13 11:00:32','2025-12-13 11:00:32',NULL);
INSERT INTO "weighing_records" VALUES(159,'128184e3-759e-42a2-a233-bbb47f32aee3','20251214001',20,'หมาย',NULL,'83--5601','อ้อยสด','001',0.0,4730.0,0.0,4730.0,'2025-12-14 11:54:04','2025-12-25 11:14:16',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-14 04:54:04','2025-12-14 04:54:04',NULL);
INSERT INTO "weighing_records" VALUES(160,'c5d1460a-da7e-4665-b394-5b051e6d4ebb','20251214002',17,'-',NULL,'มข.7812','อ้อยสด','001',0.0,33.0,1710.0,1677.0,'2025-12-14 15:12:49','2025-12-14 15:19:14',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-14 08:12:49','2025-12-14 08:12:49',NULL);
INSERT INTO "weighing_records" VALUES(161,'bb7bc347-57b7-4856-bff0-52b1111986c7','20251214003',21,'-',NULL,'บน1168','อ้อยสด','001',0.0,3570.0,1570.0,2000.0,'2025-12-14 16:36:39','2025-12-14 16:42:12',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-14 09:36:39','2025-12-14 09:36:39',NULL);
INSERT INTO "weighing_records" VALUES(162,'ffbb591f-bd0a-400c-b1f2-1ac771dd590b','20251215001',17,'-',NULL,'มข.7812','อ้อยสด','001',0.0,3210.0,1710.0,1500.0,'2025-12-15 11:55:29','2025-12-15 12:04:26',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-15 04:55:29','2025-12-15 04:55:29',NULL);
INSERT INTO "weighing_records" VALUES(163,'37ccf640-184b-49ab-be89-fff562f8f52e','20251215002',23,'พร',NULL,'ณบ-9925','อ้อยสด','001',0.0,279.0,1820.0,1541.0,'2025-12-15 16:53:22','2025-12-15 16:57:05',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-15 09:53:22','2025-12-15 09:53:22',NULL);
INSERT INTO "weighing_records" VALUES(164,'84b9b705-4a2d-4c4f-a706-efd26abaec0d','20251215003',17,'บุญเกิด จันภูงา',NULL,'มข.7812','อ้อยสด','001',0.0,2880.0,1710.0,1170.0,'2025-12-15 17:02:23','2025-12-15 17:06:18',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-15 10:02:23','2025-12-15 10:02:23',NULL);
INSERT INTO "weighing_records" VALUES(165,'d18cf64d-d629-4128-8cd3-83c29af2d753','20251215004',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน1168','อ้อยสด','001',0.0,3500.0,1580.0,1920.0,'2025-12-15 17:53:13','2025-12-15 17:58:25',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-15 10:53:13','2025-12-15 10:53:13',NULL);
INSERT INTO "weighing_records" VALUES(166,'9d28b82f-042e-47f4-be10-920caba9f874','20251216001',24,'บุญเกิด  จันภูง',NULL,'มข-7812','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-16 12:04:53','2025-12-16 12:05:01',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-16 05:04:53','2025-12-16 05:04:53',NULL);
INSERT INTO "weighing_records" VALUES(167,'10466b84-e969-469f-91d5-a4011f71591f','20251216002',25,'สุพ๊  ผ่อนจัตุรัส',NULL,'ฆฃ-7002','อ้อยสด','001',0.0,4390.0,2110.0,2280.0,'2025-12-16 15:24:47','2025-12-16 15:32:17',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-16 08:24:47','2025-12-16 08:24:47',NULL);
INSERT INTO "weighing_records" VALUES(168,'ca2d15e9-08a9-4b8d-a4f7-9ccbd184f172','20251216003',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน1168','อ้อยสด','001',0.0,4240.0,2120.0,2120.0,'2025-12-16 16:54:42','2025-12-16 16:59:12',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-16 09:54:42','2025-12-16 09:54:42',NULL);
INSERT INTO "weighing_records" VALUES(169,'37b93959-4215-45f6-a73c-4e74c622db6c','20251216004',26,'เตี้ย',NULL,'ฆฅ 3477','อ้อยสด','001',0.0,2230.0,1610.0,620.0,'2025-12-16 17:04:17','2025-12-16 17:22:52',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-16 10:04:17','2025-12-16 10:04:17',NULL);
INSERT INTO "weighing_records" VALUES(170,'76f67470-75e3-48e6-9b9d-5aca07e137da','20251216005',24,'บุญเกิด  จันภูง',NULL,'มข-7812','อ้อยสด','001',0.0,3040.0,1700.0,1340.0,'2025-12-16 17:05:51','2025-12-16 17:12:34',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-16 10:05:51','2025-12-16 10:05:51',NULL);
INSERT INTO "weighing_records" VALUES(171,'25baf7fb-efff-41e1-ad20-b5ab711d2542','20251216006',23,'พร',NULL,'ณบ-9925','อ้อยสด','001',0.0,2910.0,1810.0,1100.0,'2025-12-16 17:27:12','2025-12-16 17:31:27',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-16 10:27:12','2025-12-16 10:27:12',NULL);
INSERT INTO "weighing_records" VALUES(172,'3b4bcdc3-a571-4aef-886a-a885b20606c7','20251216007',25,'สุพ๊  ผ่อนจัตุรัส',NULL,'ฆฃ-7002','อ้อยสด','001',0.0,3900.0,2120.0,1780.0,'2025-12-16 18:22:16','2025-12-16 18:27:57',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-16 11:22:16','2025-12-16 11:22:16',NULL);
INSERT INTO "weighing_records" VALUES(173,'bb088fb6-b528-4747-9d7c-be976c96e39b','20251217001',27,'โต้้',NULL,'80-9281','อ้อยสด','001',0.0,19210.0,0.0,19210.0,'2025-12-17 09:53:01','2025-12-25 11:15:01',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-17 02:53:01','2025-12-17 02:53:01',NULL);
INSERT INTO "weighing_records" VALUES(174,'6806750b-4043-4457-bc85-a7fd6f09bbae','20251217002',28,'ชมพู่',NULL,'บท-6130','อ้อยสด','001',0.0,2590.0,1790.0,800.0,'2025-12-17 14:05:14','2025-12-17 14:13:49',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-17 07:05:14','2025-12-17 07:05:14',NULL);
INSERT INTO "weighing_records" VALUES(175,'318893f2-9f42-4e1e-977e-36eebd442e1e','20251217003',24,'บุญเกิด  จันภูง',NULL,'มข-7812','อ้อยสด','001',0.0,3100.0,1700.0,1400.0,'2025-12-17 15:16:52','2025-12-17 15:23:35',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-17 08:16:52','2025-12-17 08:16:52',NULL);
INSERT INTO "weighing_records" VALUES(176,'dbc73236-c660-45ec-b599-91ff5ee87d8a','20251217004',28,'ชมพู่',NULL,'บท-6130','อ้อยสด','001',0.0,2600.0,1780.0,820.0,'2025-12-17 16:42:20','2025-12-17 16:54:20',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-17 09:42:20','2025-12-17 09:42:20',NULL);
INSERT INTO "weighing_records" VALUES(177,'f3d157af-ad6b-4a3b-9d08-46c1c17558ee','20251217005',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน1168','อ้อยสด','001',0.0,4760.0,2120.0,2640.0,'2025-12-17 16:52:41','2025-12-17 16:57:47',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-17 09:52:41','2025-12-17 09:52:41',NULL);
INSERT INTO "weighing_records" VALUES(178,'62b34695-3f7d-4456-82fd-c82264f7683d','20251217006',23,'พร',NULL,'ณบ-9925','อ้อยสด','001',0.0,2830.0,1810.0,1020.0,'2025-12-17 16:55:46','2025-12-17 16:59:42',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-17 09:55:46','2025-12-17 09:55:46',NULL);
INSERT INTO "weighing_records" VALUES(179,'2f3ec35e-e97b-432e-bf22-1bd720645a7b','20251217007',29,'บุญเกฺิด จันภูงา',NULL,'มฃ-7812','อ้อยสด','001',0.0,2750.0,1700.0,1050.0,'2025-12-17 17:49:50','2025-12-17 17:55:46',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-17 10:49:50','2025-12-17 10:49:50',NULL);
INSERT INTO "weighing_records" VALUES(180,'4101849f-f0be-4bc5-8a6e-9b8de9e76951','20251218001',30,'ลม',NULL,'มก-7958','อ้อยสด','001',0.0,2860.0,10.0,2850.0,'2025-12-18 10:20:46','2025-12-18 10:27:46',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-18 03:20:46','2025-12-18 03:20:46',NULL);
INSERT INTO "weighing_records" VALUES(181,'76ce0cf4-5829-4080-864a-c69b594e8926','20251218002',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน1168','อ้อยสด','001',0.0,0.0,2120.0,2120.0,'2025-12-18 10:33:09','2025-12-18 11:25:23',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-18 03:33:09','2025-12-18 03:33:09',NULL);
INSERT INTO "weighing_records" VALUES(182,'26722ba0-1586-46a6-865e-88a0a7fb4a78','20251218003',29,'บุญเกฺิด จันภูงา',NULL,'มฃ-','อ้อยสด','001',0.0,3030.0,1710.0,1320.0,'2025-12-18 13:11:54','2025-12-18 13:16:55',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-18 06:11:54','2025-12-18 06:11:54',NULL);
INSERT INTO "weighing_records" VALUES(183,'c67f6b95-5959-46c2-83f2-c3778d363bbc','20251218004',28,'ชมพู่',NULL,'บท-6130','อ้อยสด','001',0.0,0.0,1790.0,1790.0,'2025-12-18 15:06:50','2025-12-18 15:10:32',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-18 08:06:50','2025-12-18 08:06:50',NULL);
INSERT INTO "weighing_records" VALUES(184,'2b098d56-ff58-4d3f-a280-cff3cb1e0359','20251218005',3,'asdfas',NULL,'1234','อ้อยสด','001',0.0,60.0,0.0,60.0,'2025-12-18 15:27:23','2025-12-18 15:27:31',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-18 08:27:23','2025-12-18 08:27:23',NULL);
INSERT INTO "weighing_records" VALUES(185,'175e5dee-09ca-4afc-83ad-440cfbe64a90','20251218006',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,4130.0,21.0,4109.0,'2025-12-18 16:42:32','2025-12-18 16:47:40',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-18 09:42:32','2025-12-18 09:42:32',NULL);
INSERT INTO "weighing_records" VALUES(186,'00702e30-a319-491d-aa7e-1ffbb99587a0','20251218007',31,'ม่่วน',NULL,'ฆข-2421','อ้อยสด','001',0.0,2410.0,1470.0,940.0,'2025-12-18 16:55:48','2025-12-18 17:00:19',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-18 09:55:48','2025-12-18 09:55:48',NULL);
INSERT INTO "weighing_records" VALUES(187,'00d87203-135d-4d00-8b63-014e9550c1a5','20251218008',32,'โชค',NULL,'ฆค-4408','อ้อยสด','001',0.0,5730.0,3230.0,2500.0,'2025-12-18 17:13:53','2025-12-18 17:19:42',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-18 10:13:53','2025-12-18 10:13:53',NULL);
INSERT INTO "weighing_records" VALUES(188,'22f25942-9da4-4b47-bb48-e8f2f47f6624','20251218009',33,'บุญเกิด  จันภูงา',NULL,'ฆฃ-7812','อ้อยสด','001',0.0,0.0,1700.0,1700.0,'2025-12-18 17:44:53','2025-12-18 17:48:52',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-18 10:44:53','2025-12-18 10:44:53',NULL);
INSERT INTO "weighing_records" VALUES(189,'72885332-f708-40a0-ad43-d75e175e2763','20251219001',34,'เรน',NULL,'82-5174','อ้อยสด','001',0.0,7270.0,589.0,6681.0,'2025-12-19 12:41:23','2025-12-19 12:50:07',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-19 05:41:23','2025-12-19 05:41:23',NULL);
INSERT INTO "weighing_records" VALUES(190,'8a6fe444-2e35-4d59-bb4b-22bb0fbe96c7','20251219002',28,'ชมพู่',NULL,'บท-6130','อ้อยสด','001',0.0,2440.0,1780.0,660.0,'2025-12-19 13:05:08','2025-12-19 13:11:02',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-19 06:05:08','2025-12-19 06:05:08',NULL);
INSERT INTO "weighing_records" VALUES(191,'c275bd9f-b0ba-4419-834a-17a99d786b2a','20251219003',35,'บุญเกิด  จันภูงา',NULL,'ฆข-7812','อ้อยสด','001',0.0,2930.0,1700.0,1230.0,'2025-12-19 13:39:34','2025-12-19 13:44:54',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-19 06:39:34','2025-12-19 06:39:34',NULL);
INSERT INTO "weighing_records" VALUES(192,'e2812b6f-aafb-4399-a0fc-c06a9fc88b39','20251219004',23,'พร',NULL,'ณบ-9925','อ้อยสด','001',0.0,3270.0,1900.0,1370.0,'2025-12-19 13:43:32','2025-12-19 13:47:39',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-19 06:43:32','2025-12-19 06:43:32',NULL);
INSERT INTO "weighing_records" VALUES(193,'15343fd2-cb0f-4434-aae6-02176a7a8275','20251219005',36,'บาส',NULL,'3ฒผ-2782','อ้อยสด','001',0.0,3100.0,1930.0,1170.0,'2025-12-19 14:51:44','2025-12-19 15:06:10',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-19 07:51:44','2025-12-19 07:51:44',NULL);
INSERT INTO "weighing_records" VALUES(194,'8712990b-1057-42cd-8f39-626ec5f40c6e','20251219006',36,'บาส',NULL,'3ฒผ-2782','อ้อยสด','001',0.0,3280.0,930.0,2350.0,'2025-12-19 16:48:16','2025-12-19 17:02:15',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-19 09:48:16','2025-12-19 09:48:16',NULL);
INSERT INTO "weighing_records" VALUES(195,'4723b4d5-8599-4292-b085-62479de03fca','20251219007',31,'ม่่วน',NULL,'ฆข-2421','อ้อยสด','001',0.0,0.0,480.0,480.0,'2025-12-19 17:04:21','2025-12-19 17:10:27',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-19 10:04:21','2025-12-19 10:04:21',NULL);
INSERT INTO "weighing_records" VALUES(196,'63aa6f7d-c458-4b55-95a7-0913fe74ae33','20251219008',37,'สนอง',NULL,'82-3858','อ้อยสด','001',0.0,12570.0,12560.0,10.0,'2025-12-19 17:08:46','2025-12-19 17:17:25',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-19 10:08:46','2025-12-19 10:08:46',NULL);
INSERT INTO "weighing_records" VALUES(197,'8ddff3f1-1d57-4976-8475-0e78da436c31','20251219009',28,'ชมพู่',NULL,'บท-6130','อ้อยสด','001',0.0,2310.0,1780.0,530.0,'2025-12-19 17:14:25','2025-12-19 17:19:47',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-19 10:14:25','2025-12-19 10:14:25',NULL);
INSERT INTO "weighing_records" VALUES(198,'7af27fa3-b762-4f4f-9386-87dc555fb2c5','20251219010',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,4630.0,21.0,4609.0,'2025-12-19 17:22:15','2025-12-19 17:27:59',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-19 10:22:15','2025-12-19 10:22:15',NULL);
INSERT INTO "weighing_records" VALUES(199,'546e7b4f-9634-4b56-98db-1648cc47f711','20251219011',38,'บุญเกิด  จันภูงา',NULL,'ฆข-8712','อ้อยสด','001',0.0,2960.0,1700.0,1260.0,'2025-12-19 17:55:24','2025-12-19 17:59:56',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-19 10:55:24','2025-12-19 10:55:24',NULL);
INSERT INTO "weighing_records" VALUES(200,'b900e940-fc1f-49f1-8078-d2b037227547','20251219012',32,'โชค',NULL,'ฆค-4408','อ้อยสด','001',0.0,7780.0,7780.0,0.0,'2025-12-19 18:02:09','2025-12-19 18:03:52',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-19 11:02:09','2025-12-19 11:02:09',NULL);
INSERT INTO "weighing_records" VALUES(201,'14d1d0cb-ea4f-4965-b401-9c98490f463a','20251219013',39,'สุพ๊  ผ่อนจัตุรัส',NULL,'ฆข-7002','อ้อยสด','001',0.0,5390.0,2120.0,3270.0,'2025-12-19 18:10:26','2025-12-19 18:22:03',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-19 11:10:26','2025-12-19 11:10:26',NULL);
INSERT INTO "weighing_records" VALUES(202,'80933682-b0b8-4eef-abb4-32465838248e','20251220001',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,3880.0,2130.0,1750.0,'2025-12-20 10:38:56','2025-12-20 10:43:30',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-20 03:38:56','2025-12-20 03:38:56',NULL);
INSERT INTO "weighing_records" VALUES(203,'f2b8e096-bf81-4080-87ec-c65fd842f7c1','20251220002',36,'บาส',NULL,'3ฒผ-2782','อ้อยสด','001',0.0,3240.0,1930.0,1310.0,'2025-12-20 10:58:15','2025-12-20 11:14:37',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-20 03:58:15','2025-12-20 03:58:15',NULL);
INSERT INTO "weighing_records" VALUES(204,'9a6ab975-d972-4765-8267-4a42c9bb7499','20251220003',35,'บุญเกิด  จันภูงา',NULL,'ฆข-7812','อ้อยสด','001',0.0,3070.0,1710.0,1360.0,'2025-12-20 11:54:42','2025-12-20 11:59:19',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-20 04:54:42','2025-12-20 04:54:42',NULL);
INSERT INTO "weighing_records" VALUES(205,'24af6d39-0959-433d-bb22-9e6bcecd799d','20251220004',36,'บาส',NULL,'3ฒผ-2782','อ้อยสด','001',0.0,37.0,1930.0,1893.0,'2025-12-20 15:01:40','2025-12-20 15:17:50',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-20 08:01:40','2025-12-20 08:01:40',NULL);
INSERT INTO "weighing_records" VALUES(206,'f708c24c-15e0-45a2-bea5-aa99343b798a','20251220005',40,'ยัน',NULL,'ฆค-1153','อ้อยสด','001',0.0,3.0,2700.0,2697.0,'2025-12-20 15:22:41','2025-12-20 15:37:47',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-20 08:22:41','2025-12-20 08:22:41',NULL);
INSERT INTO "weighing_records" VALUES(207,'3c22df17-afe5-4ca2-b5a6-caa19c2c4816','20251220006',41,'พินิจ',NULL,'ฆค-3054','อ้อยสด','001',0.0,1990.0,1430.0,560.0,'2025-12-20 16:59:03','2025-12-20 17:06:18',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-20 09:59:03','2025-12-20 09:59:03',NULL);
INSERT INTO "weighing_records" VALUES(208,'8c77b929-7d21-49c1-b869-9696a4e2c902','20251220007',31,'ม่่วน',NULL,'ฆข-2421','อ้อยสด','001',0.0,26.0,1480.0,1454.0,'2025-12-20 17:03:11','2025-12-20 17:08:51',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-20 10:03:11','2025-12-20 10:03:11',NULL);
INSERT INTO "weighing_records" VALUES(209,'eee3f1a2-7c17-4729-b01d-d7ff7f2625ec','20251220008',40,'ยัน',NULL,'ฆค-1153','อ้อยสด','001',0.0,3880.0,2670.0,1210.0,'2025-12-20 17:10:50','2025-12-20 17:20:38',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-20 10:10:50','2025-12-20 10:10:50',NULL);
INSERT INTO "weighing_records" VALUES(210,'bc4aebc6-e126-484d-a65f-196f0f0d9c42','20251220009',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,4380.0,2120.0,2260.0,'2025-12-20 17:13:23','2025-12-20 17:23:10',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-20 10:13:23','2025-12-20 10:13:23',NULL);
INSERT INTO "weighing_records" VALUES(211,'29d612d7-5461-493e-8a86-08db18dac44e','20251220010',35,'บุญเกิด  จันภูงา',NULL,'ฆข-7812','อ้อยสด','001',0.0,3460.0,1710.0,1750.0,'2025-12-20 17:58:26','2025-12-20 18:06:06',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-20 10:58:26','2025-12-20 10:58:26',NULL);
INSERT INTO "weighing_records" VALUES(212,'debb21a8-0653-485d-bdbf-885e8914ee45','20251220011',32,'โชค',NULL,'ฆค-4408','อ้อยสด','001',0.0,7060.0,3220.0,3840.0,'2025-12-20 18:12:57','2025-12-20 18:18:58',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-20 11:12:57','2025-12-20 11:12:57',NULL);
INSERT INTO "weighing_records" VALUES(213,'0f48f494-192b-42e1-b188-9ec70f8de3d6','20251221001',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,3850.0,120.0,3730.0,'2025-12-21 10:27:48','2025-12-21 10:31:53',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-21 03:27:48','2025-12-21 03:27:48',NULL);
INSERT INTO "weighing_records" VALUES(214,'bb0fa9b3-5fa8-4e9b-af0c-c24be999297a','20251221002',40,'ยัน',NULL,'ฆค-1153','อ้อยสด','001',0.0,3750.0,2630.0,1120.0,'2025-12-21 10:56:47','2025-12-21 11:03:53',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-21 03:56:47','2025-12-21 03:56:47',NULL);
INSERT INTO "weighing_records" VALUES(215,'1b3af864-122d-4dcc-856a-3dde5924fada','20251221003',35,'บุญเกิด  จันภูงา',NULL,'ฆข-7812','อ้อยสด','001',0.0,2570.0,1710.0,860.0,'2025-12-21 16:58:02','2025-12-21 17:05:10',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-21 09:58:02','2025-12-21 09:58:02',NULL);
INSERT INTO "weighing_records" VALUES(216,'f5a52026-2de4-493c-bcf7-f909e9a00fc8','20251221004',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,4290.0,2120.0,2170.0,'2025-12-21 17:16:28','2025-12-21 17:22:12',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-21 10:16:28','2025-12-21 10:16:28',NULL);
INSERT INTO "weighing_records" VALUES(217,'7078fc2c-eeba-4cae-981c-31088f22abfe','20251221005',31,'ม่่วน',NULL,'ฆข-2421','อ้อยสด','001',0.0,3010.0,1500.0,1510.0,'2025-12-21 17:37:53','2025-12-21 17:42:37',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-21 10:37:53','2025-12-21 10:37:53',NULL);
INSERT INTO "weighing_records" VALUES(218,'31a2cf73-818b-4f77-885b-5018da1992ca','20251222001',23,'พร',NULL,'ณบ-9925','อ้อยสด','001',0.0,2240.0,1780.0,460.0,'2025-12-22 10:02:39','2025-12-22 10:06:51',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-22 03:02:39','2025-12-22 03:02:39',NULL);
INSERT INTO "weighing_records" VALUES(219,'860cb0d5-5165-43fd-b105-009643dd4dc2','20251222002',42,'เสน่ห์',NULL,'ตฆ-489','อ้อยสด','001',0.0,4070.0,2310.0,1760.0,'2025-12-22 11:18:14','2025-12-22 11:28:43',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-22 04:18:14','2025-12-22 04:18:14',NULL);
INSERT INTO "weighing_records" VALUES(220,'66cfe4c6-f40d-441b-bf12-0c3e062f2e06','20251222003',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,400.0,2130.0,1730.0,'2025-12-22 13:07:16','2025-12-22 13:11:42',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-22 06:07:16','2025-12-22 06:07:16',NULL);
INSERT INTO "weighing_records" VALUES(221,'3780a067-c665-4da3-a3f2-9c3028ae0c80','20251222004',23,'พร',NULL,'ณบ-9925','อ้อยสด','001',0.0,2960.0,1770.0,1190.0,'2025-12-22 16:40:31','2025-12-22 16:43:53',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-22 09:40:31','2025-12-22 09:40:31',NULL);
INSERT INTO "weighing_records" VALUES(222,'e940a72d-961c-48ae-bb40-03124674223f','20251222005',3,'asdfas',NULL,'1234','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-22 16:51:26','2025-12-22 16:51:32',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-22 09:51:26','2025-12-22 09:51:26',NULL);
INSERT INTO "weighing_records" VALUES(223,'d61ceaa3-9370-4595-86e5-e4359ec5772e','20251222006',3,'asdfas',NULL,'1234','อ้อยสด','001',0.0,60.0,0.0,60.0,'2025-12-22 16:52:09','2025-12-22 16:52:16',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-22 09:52:09','2025-12-22 09:52:09',NULL);
INSERT INTO "weighing_records" VALUES(224,'e14210bc-adea-4d62-95d8-1193755e9543','20251222007',3,'asdfas',NULL,'1234','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-22 16:56:21','2025-12-22 16:56:25',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-22 09:56:21','2025-12-22 09:56:21',NULL);
INSERT INTO "weighing_records" VALUES(225,'242a1686-5209-46b3-bc96-cf5dd8e80c44','20251222008',23,'พร',NULL,'ณบ-9925','อ้อยสด','001',0.0,0.0,0.0,0.0,'2025-12-22 17:11:20','2025-12-22 17:11:23',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-22 10:11:20','2025-12-22 10:11:20',NULL);
INSERT INTO "weighing_records" VALUES(226,'d9b26ffd-b956-4bd9-8ab3-234cf5198773','20251222009',29,'บุญเกฺิด จันภูงา',NULL,'มฃ-7812','อ้อยสด','001',0.0,2720.0,1700.0,1020.0,'2025-12-22 17:25:14','2025-12-22 17:29:40',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-22 10:25:14','2025-12-22 10:25:14',NULL);
INSERT INTO "weighing_records" VALUES(227,'b1f4991f-9990-4afb-808a-43a16bba5d5d','20251222010',31,'ม่่วน',NULL,'ฆข-2421','อ้อยสด','001',0.0,3000.0,14.0,2986.0,'2025-12-22 17:37:45','2025-12-22 17:42:33',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-22 10:37:45','2025-12-22 10:37:45',NULL);
INSERT INTO "weighing_records" VALUES(228,'332f4a9c-7db8-49ed-9871-c92f94805402','20251223001',42,'เสน่ห์',NULL,'ตฆ-489','อ้อยสด','001',0.0,3930.0,0.0,3930.0,'2025-12-23 10:03:50','2025-12-23 10:08:28',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-23 03:03:50','2025-12-23 03:03:50',NULL);
INSERT INTO "weighing_records" VALUES(229,'17ca5fc9-73a3-4c97-bff4-45055ec275c3','20251223002',43,'ไก่',NULL,'700-6444','อ้อยสด','001',0.0,6120.0,0.0,6120.0,'2025-12-23 11:40:27','2025-12-23 11:57:42',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-23 04:40:27','2025-12-23 04:40:27',NULL);
INSERT INTO "weighing_records" VALUES(230,'36edf223-74ff-47c0-9cff-044376614e5c','20251223003',44,'แบ๊ง',NULL,'8065','อ้อยสด','001',0.0,17280.0,0.0,17280.0,'2025-12-23 12:16:44','2025-12-23 12:17:56',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-23 05:16:44','2025-12-23 05:16:44',NULL);
INSERT INTO "weighing_records" VALUES(231,'900c43e8-a319-46ab-9a32-ea9b954ea966','20251223004',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,3760.0,21.0,3739.0,'2025-12-23 14:33:18','2025-12-23 14:37:43',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-23 07:33:18','2025-12-23 07:33:18',NULL);
INSERT INTO "weighing_records" VALUES(232,'8a2619c9-444f-4f3f-8218-83a4b8ec7549','20251223005',23,'พร',NULL,'ณบ-9925','อ้อยสด','001',0.0,3160.0,770.0,2390.0,'2025-12-23 15:23:27','2025-12-23 15:27:52',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-23 08:23:27','2025-12-23 08:23:27',NULL);
INSERT INTO "weighing_records" VALUES(233,'4c917b5a-4082-4918-817d-4a90e3822381','20251223006',45,'นาย',NULL,'81-1515','อ้อยสด','001',0.0,17360.0,0.0,17360.0,'2025-12-23 15:51:20','2025-12-23 15:52:18',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-23 08:51:20','2025-12-23 08:51:20',NULL);
INSERT INTO "weighing_records" VALUES(234,'096f8104-49af-4cb9-a662-6f71f457d4b7','20251223007',36,'บาส',NULL,'3ฒผ-2782','อ้อยสด','001',0.0,1780.0,660.0,1120.0,'2025-12-23 16:28:23','2025-12-23 16:41:57',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-23 09:28:23','2025-12-23 09:28:23',NULL);
INSERT INTO "weighing_records" VALUES(235,'e4f8e0e3-5d1e-4db7-9220-9e704fe27f30','20251223008',31,'ม่่วน',NULL,'ฆข-2421','อ้อยสด','001',0.0,3000.0,1490.0,1510.0,'2025-12-23 17:12:43','2025-12-23 17:17:23',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-23 10:12:43','2025-12-23 10:12:43',NULL);
INSERT INTO "weighing_records" VALUES(236,'9cc6f060-1ee9-4183-ac7c-c4707af0e2c6','20251223009',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,3700.0,2130.0,1570.0,'2025-12-23 17:25:14','2025-12-23 17:30:19',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-23 10:25:14','2025-12-23 10:25:14',NULL);
INSERT INTO "weighing_records" VALUES(237,'c5709fc7-0e8c-4a3b-aa46-d2b2b7b7e8c1','20251223010',35,'บุญเกิด  จันภูงา',NULL,'ฆข-7812','อ้อยสด','001',0.0,2830.0,1700.0,1130.0,'2025-12-23 17:36:20','2025-12-23 17:41:09',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-23 10:36:20','2025-12-23 10:36:20',NULL);
INSERT INTO "weighing_records" VALUES(238,'f3045750-2656-4c30-98aa-3349bc4d1238','20251224001',42,'เสน่ห์',NULL,'ตฆ-489','อ้อยสด','001',0.0,381.0,2300.0,1919.0,'2025-12-24 09:58:08','2025-12-24 10:04:08',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 02:58:08','2025-12-24 02:58:08',NULL);
INSERT INTO "weighing_records" VALUES(239,'68893484-fc1c-4afa-9fbd-c2e9db70c5f5','20251224002',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,391.0,2130.0,1739.0,'2025-12-24 10:58:36','2025-12-24 11:02:47',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 03:58:36','2025-12-24 03:58:36',NULL);
INSERT INTO "weighing_records" VALUES(240,'1551309d-7cf2-41dc-9e44-38e7e066a536','20251224003',39,'สุพ๊  ผ่อนจัตุรัส',NULL,'ฆข-7002','อ้อยสด','001',0.0,4330.0,2110.0,2220.0,'2025-12-24 11:07:13','2025-12-24 11:12:03',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 04:07:13','2025-12-24 04:07:13',NULL);
INSERT INTO "weighing_records" VALUES(241,'d1934947-2526-4657-8cdd-fd67d4551107','20251224004',46,'ยุวนันท์',NULL,'ฆง-1556','อ้อยสด','001',0.0,4260.0,1860.0,2400.0,'2025-12-24 12:38:09','2025-12-24 12:49:03',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 05:38:09','2025-12-24 05:38:09',NULL);
INSERT INTO "weighing_records" VALUES(242,'c4a47052-8352-46dd-bb39-8abe6f454af3','20251224005',46,'ยุวนันท์',NULL,'ฆง-1556','อ้อยสด','001',0.0,0.0,1860.0,1860.0,'2025-12-24 14:19:14','2025-12-24 14:23:30',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 07:19:14','2025-12-24 07:19:14',NULL);
INSERT INTO "weighing_records" VALUES(243,'d263ed75-9b72-4c70-b747-3f1c9e96216c','20251224006',39,'สุพ๊  ผ่อนจัตุรัส',NULL,'ฆข-7002','อ้อยสด','001',0.0,3970.0,2110.0,1860.0,'2025-12-24 14:45:35','2025-12-24 14:52:05',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 07:45:35','2025-12-24 07:45:35',NULL);
INSERT INTO "weighing_records" VALUES(244,'56b866d6-6d5f-49a0-95ea-7b6c92e4ad4d','20251224007',36,'บาส',NULL,'3ฒผ-2782','อ้อยสด','001',0.0,3590.0,1930.0,1660.0,'2025-12-24 14:50:55','2025-12-24 15:04:22',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 07:50:55','2025-12-24 07:50:55',NULL);
INSERT INTO "weighing_records" VALUES(245,'bf66856a-97a6-4b95-8704-664ae1682613','20251224008',36,'บาส',NULL,'3ฒผ-2782','อ้อยสด','001',0.0,2750.0,193.0,2557.0,'2025-12-24 16:44:59','2025-12-24 16:53:38',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 09:44:59','2025-12-24 09:44:59',NULL);
INSERT INTO "weighing_records" VALUES(246,'a251fbfd-4911-445a-a3d9-bf6617c0c18c','20251224009',47,'ทองแดง',NULL,'ฆก-5399','อ้อยสด','001',0.0,4910.0,175.0,4735.0,'2025-12-24 16:51:11','2025-12-24 17:05:06',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 09:51:11','2025-12-24 09:51:11',NULL);
INSERT INTO "weighing_records" VALUES(247,'02f55ba9-d55e-4513-b171-e188103191ba','20251224010',42,'เสน่ห์',NULL,'ตฆ-489','อ้อยสด','001',0.0,40.0,1300.0,1260.0,'2025-12-24 16:52:20','2025-12-24 16:58:34',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 09:52:20','2025-12-24 09:52:20',NULL);
INSERT INTO "weighing_records" VALUES(248,'e567a27b-d94d-4214-b47c-a5ff953e6474','20251224011',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,3930.0,2130.0,1800.0,'2025-12-24 17:00:51','2025-12-24 17:07:08',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 10:00:51','2025-12-24 10:00:51',NULL);
INSERT INTO "weighing_records" VALUES(249,'2b4fc781-2f69-4b29-a770-fb31b945f10b','20251224012',37,'สนอง',NULL,'82-3858','อ้อยสด','001',0.0,9420.0,9420.0,0.0,'2025-12-24 17:15:49','2025-12-24 17:15:58',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 10:15:49','2025-12-24 10:15:49',NULL);
INSERT INTO "weighing_records" VALUES(250,'84a68030-49a6-44f9-b1bd-71c7303197dc','20251224013',23,'พร',NULL,'ณบ-9925','อ้อยสด','001',0.0,0.0,1780.0,1780.0,'2025-12-24 17:19:22','2025-12-24 17:25:15',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 10:19:22','2025-12-24 10:19:22',NULL);
INSERT INTO "weighing_records" VALUES(251,'a9090129-7c3d-453d-8ffe-62ae3dfad6cf','20251224014',48,'ประคอง',NULL,'ฆก-3623','อ้อยสด','001',0.0,3450.0,184.0,3266.0,'2025-12-24 17:49:12','2025-12-24 17:56:50',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 10:49:12','2025-12-24 10:49:12',NULL);
INSERT INTO "weighing_records" VALUES(252,'d4552fbd-e818-4d42-81b4-15d42793c69d','20251224015',39,'สุพ๊  ผ่อนจัตุรัส',NULL,'ฆข-7002','อ้อยสด','001',0.0,41.0,2.0,39.0,'2025-12-24 18:08:53','2025-12-24 18:15:26',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 11:08:53','2025-12-24 11:08:53',NULL);
INSERT INTO "weighing_records" VALUES(253,'f79b1f32-1cc7-4756-9b7e-1699b20b4d58','20251224016',31,'ม่่วน',NULL,'ฆข-2421','อ้อยสด','001',0.0,3.0,1480.0,1477.0,'2025-12-24 18:11:25','2025-12-24 18:19:17',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-24 11:11:25','2025-12-24 11:11:25',NULL);
INSERT INTO "weighing_records" VALUES(254,'58fa9271-4b1a-453a-aa56-13178ae14827','20251225001',39,'สุพ๊  ผ่อนจัตุรัส',NULL,'ฆข-7002','อ้อยสด','001',0.0,4270.0,2120.0,2150.0,'2025-12-25 09:24:55','2025-12-25 09:33:19',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-25 02:24:55','2025-12-25 02:24:55',NULL);
INSERT INTO "weighing_records" VALUES(255,'98b947a7-e14b-4427-8dd1-85b36c8ec32e','20251225002',41,'พินิจ',NULL,'ฆค-3054','อ้อยสด','001',0.0,2540.0,143.0,2397.0,'2025-12-25 09:26:57','2025-12-25 09:41:29',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-25 02:26:57','2025-12-25 02:26:57',NULL);
INSERT INTO "weighing_records" VALUES(256,'b2e56440-0a85-45d2-b395-9e7ac1289d07','20251225003',49,'แมน',NULL,'84-3867','อ้อยสด','001',0.0,20.0,0.0,20.0,'2025-12-25 09:47:41','2025-12-25 09:49:50',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-25 02:47:41','2025-12-25 02:47:41',NULL);
INSERT INTO "weighing_records" VALUES(257,'818f5194-fdf1-4fbe-98f0-b6bbb0d2a876','20251225004',40,'ยัน',NULL,'ฆค-1153','อ้อยสด','001',0.0,3430.0,265.0,3165.0,'2025-12-25 09:54:14','2025-12-25 09:59:41',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-25 02:54:14','2025-12-25 02:54:14',NULL);
INSERT INTO "weighing_records" VALUES(258,'ca1beef3-17cb-4c41-bd3e-87e39002b04c','20251225005',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,3640.0,215.0,3425.0,'2025-12-25 10:46:36','2025-12-25 10:51:56',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-25 03:46:36','2025-12-25 03:46:36',NULL);
INSERT INTO "weighing_records" VALUES(259,'6b0606cb-c7a1-41d9-abeb-d5d666ed3d7b','20251225006',50,'นง',NULL,'ตง-544','อ้อยสด','001',0.0,8080.0,0.0,8080.0,'2025-12-25 11:10:10','2025-12-25 11:13:10',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-25 04:10:10','2025-12-25 04:10:10',NULL);
INSERT INTO "weighing_records" VALUES(260,'470882a8-9cf8-48d3-b931-f8d8fb69f76a','20251225007',41,'พินิจ',NULL,'ฆค-3054','อ้อยสด','001',0.0,30.0,1420.0,1390.0,'2025-12-25 11:17:23','2025-12-25 11:22:34',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2025-12-25 04:17:23','2025-12-25 04:17:23',NULL);
INSERT INTO "weighing_records" VALUES(261,'66b0dfc1-fc10-4f1f-9b44-9b112623f5ec','20260103001',5,'บททททท',NULL,'บท-5678','อ้อยสด','001',0.0,0.0,0.0,0.0,'2026-01-03 10:28:47','2026-01-03 10:28:59',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-03 03:28:47','2026-01-03 03:28:47',NULL);
INSERT INTO "weighing_records" VALUES(262,'f7037f29-9bd4-4e90-9695-b9628b5e72e1','20260103002',41,'พินิจ',NULL,'ฆค-3054','อ้อยสด','001',0.0,2630.0,1430.0,1200.0,'2026-01-03 10:33:32','2026-01-03 10:41:38',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-03 03:33:32','2026-01-03 03:33:32',NULL);
INSERT INTO "weighing_records" VALUES(263,'aadf1633-aca2-434d-be24-4fbc7fed2b47','20260103003',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,0.0,2150.0,2150.0,'2026-01-03 10:56:09','2026-01-03 10:56:51',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-03 03:56:09','2026-01-03 03:56:09',NULL);
INSERT INTO "weighing_records" VALUES(264,'e524266f-a9cd-485a-92d6-d7bde08d8073','20260103004',3,'asdfas',NULL,'1234','อ้อยสด','001',0.0,60.0,0.0,60.0,'2026-01-03 11:02:11','2026-01-03 11:02:22',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-03 04:02:11','2026-01-03 04:02:11',NULL);
INSERT INTO "weighing_records" VALUES(265,'12275ddb-edd7-4c7a-a53b-6c4f4e33c616','20260103005',3,'asdfas',NULL,'1234','อ้อยสด','001',0.0,0.0,0.0,0.0,'2026-01-03 15:40:29','2026-01-03 15:41:11',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-03 08:40:29','2026-01-03 08:40:29',NULL);
INSERT INTO "weighing_records" VALUES(266,'edb1e16c-320d-41ff-aabd-271ec311d0dd','20260103006',51,'โย',NULL,'84-2206','อ้อยสด','001',0.0,27980.0,0.0,27980.0,'2026-01-03 16:41:51','2026-01-03 16:42:54',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-03 09:41:51','2026-01-03 09:41:51',NULL);
INSERT INTO "weighing_records" VALUES(267,'d9819634-3d00-4a36-9e1e-fa75187417a0','20260103007',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,4160.0,0.0,4160.0,'2026-01-03 16:45:50','2026-01-03 16:49:54',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-03 09:45:50','2026-01-03 09:45:50',NULL);
INSERT INTO "weighing_records" VALUES(268,'0c8a5c7b-aa15-4efc-84aa-1d755d36f6dd','20260103008',47,'ทองแดง',NULL,'ฆก-5399','อ้อยสด','001',0.0,3760.0,1730.0,2030.0,'2026-01-03 16:47:36','2026-01-03 16:55:59',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-03 09:47:36','2026-01-03 09:47:36',NULL);
INSERT INTO "weighing_records" VALUES(269,'33b74137-5946-45cc-bbf6-04e84e31c042','20260103009',31,'ม่่วน',NULL,'ฆข-2421','อ้อยสด','001',0.0,0.0,1480.0,1480.0,'2026-01-03 17:22:04','2026-01-03 17:28:01',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-03 10:22:04','2026-01-03 10:22:04',NULL);
INSERT INTO "weighing_records" VALUES(270,'1c505354-0c94-4fde-b5d5-8b4190ea8130','20260103010',39,'สุพ๊  ผ่อนจัตุรัส',NULL,'ฆข-7002','อ้อยสด','001',0.0,3400.0,2120.0,1280.0,'2026-01-03 18:28:12','2026-01-03 18:34:59',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-03 11:28:12','2026-01-03 11:28:12',NULL);
INSERT INTO "weighing_records" VALUES(271,'e5612c23-b738-4282-a4e5-c06df8bb8d0a','20260103011',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,34.0,2120.0,2086.0,'2026-01-03 18:45:00','2026-01-03 18:53:11',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-03 11:45:00','2026-01-03 11:45:00',NULL);
INSERT INTO "weighing_records" VALUES(272,'1e5cf2f7-402d-4b61-ab38-6a07862fd7be','20260104001',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,4630.0,2130.0,2500.0,'2026-01-04 09:23:56','2026-01-04 09:35:33',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 02:23:56','2026-01-04 02:23:56',NULL);
INSERT INTO "weighing_records" VALUES(273,'61102693-81b3-418c-a26b-0ffb6b7cf0c5','20260104002',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,5160.0,2120.0,3040.0,'2026-01-04 11:21:27','2026-01-04 11:29:52',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 04:21:27','2026-01-04 04:21:27',NULL);
INSERT INTO "weighing_records" VALUES(274,'27812deb-82da-452e-a250-27675887c440','20260104003',53,'เนา',NULL,'บท-1403','อ้อยสด','001',0.0,1980.0,13.0,1967.0,'2026-01-04 11:35:28','2026-01-04 11:40:01',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 04:35:28','2026-01-04 04:35:28',NULL);
INSERT INTO "weighing_records" VALUES(275,'c157f2df-8ac0-4df9-9768-e0a240169a17','20260104004',54,'เท่ห์',NULL,'83-8486','อ้อยสด','001',0.0,6900.0,3830.0,3070.0,'2026-01-04 12:18:33','2026-01-04 12:31:08',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 05:18:33','2026-01-04 05:18:33',NULL);
INSERT INTO "weighing_records" VALUES(276,'70cb0739-023b-4788-b7ff-6f6152c09dfb','20260104005',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,5100.0,2130.0,2970.0,'2026-01-04 12:49:44','2026-01-04 12:56:01',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 05:49:44','2026-01-04 05:49:44',NULL);
INSERT INTO "weighing_records" VALUES(277,'159c47cb-4fd8-45ab-8afb-ab299c9db17a','20260104006',55,'จำลอง',NULL,'ฮ-5634','อ้อยสด','001',0.0,3410.0,1490.0,1920.0,'2026-01-04 13:00:55','2026-01-04 13:05:20',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 06:00:55','2026-01-04 06:00:55',NULL);
INSERT INTO "weighing_records" VALUES(278,'4a18a5e9-330d-4b92-b975-8b0e6635a6d6','20260104007',39,'สุพ๊  ผ่อนจัตุรัส',NULL,'ฆข-7002','อ้อยสด','001',0.0,3880.0,2120.0,1760.0,'2026-01-04 13:41:29','2026-01-04 13:47:39',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 06:41:29','2026-01-04 06:41:29',NULL);
INSERT INTO "weighing_records" VALUES(279,'cd5ff9d0-9959-4dd9-b999-f7b77ad4ba4d','20260104008',32,'โชค',NULL,'ฆค-4408','อ้อยสด','001',0.0,4530.0,3270.0,1260.0,'2026-01-04 14:08:20','2026-01-04 14:15:36',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 07:08:20','2026-01-04 07:08:20',NULL);
INSERT INTO "weighing_records" VALUES(280,'619d3bd2-3ec0-44cc-b62e-a0566a76e8e6','20260104009',56,'แมว',NULL,'ฆข-3010','อ้อยสด','001',0.0,3690.0,0.0,3690.0,'2026-01-04 14:49:08','2026-01-04 14:49:42',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 07:49:08','2026-01-04 07:49:08',NULL);
INSERT INTO "weighing_records" VALUES(281,'620d3ff6-4e76-4e22-8c06-b3380528153a','20260104010',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,4000.0,2140.0,1860.0,'2026-01-04 14:57:31','2026-01-04 15:01:36',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 07:57:31','2026-01-04 07:57:31',NULL);
INSERT INTO "weighing_records" VALUES(282,'5da8a65e-bf14-4c13-bdc0-daf4ee89a617','20260104011',53,'เนา',NULL,'บท-1403','อ้อยสด','001',0.0,2350.0,1350.0,1000.0,'2026-01-04 15:53:03','2026-01-04 15:58:05',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 08:53:03','2026-01-04 08:53:03',NULL);
INSERT INTO "weighing_records" VALUES(283,'a1dadc45-3fff-4fc9-8390-a9bbe0d2ffbb','20260104012',21,'สมพงษ์ อาบสุวรรณ์',NULL,'บน-1168','อ้อยสด','001',0.0,4480.0,2150.0,2330.0,'2026-01-04 16:08:17','2026-01-04 16:14:36',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 09:08:17','2026-01-04 09:08:17',NULL);
INSERT INTO "weighing_records" VALUES(284,'603719ad-b2e3-422f-8ac7-b5ee8303152f','20260104013',57,'แดง',NULL,'83-1519','อ้อยสด','001',0.0,19820.0,19820.0,0.0,'2026-01-04 16:31:14','2026-01-04 16:31:44',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 09:31:14','2026-01-04 09:31:14',NULL);
INSERT INTO "weighing_records" VALUES(285,'ec6fdbe9-ae17-440a-8c70-3282b16c3c62','20260104014',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,5100.0,2130.0,2970.0,'2026-01-04 16:36:34','2026-01-04 16:41:17',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 09:36:34','2026-01-04 09:36:34',NULL);
INSERT INTO "weighing_records" VALUES(286,'5196c099-5623-4dd9-848c-e7195ff87858','20260104015',48,'ประคอง',NULL,'ฆก-3623','อ้อยสด','001',0.0,3950.0,1850.0,2100.0,'2026-01-04 17:02:13','2026-01-04 17:08:05',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 10:02:13','2026-01-04 10:02:13',NULL);
INSERT INTO "weighing_records" VALUES(287,'0467e7d7-133f-4e54-ac13-c562c9533844','20260104016',47,'ทองแดง',NULL,'ฆก-5399','อ้อยสด','001',0.0,4200.0,1720.0,2480.0,'2026-01-04 17:10:48','2026-01-04 17:16:41',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 10:10:48','2026-01-04 10:10:48',NULL);
INSERT INTO "weighing_records" VALUES(288,'bf8697d4-e7c5-4fca-88e8-a5e40f51b843','20260104017',53,'เนา',NULL,'บท-1403','อ้อยสด','001',0.0,2420.0,1360.0,1060.0,'2026-01-04 17:20:09','2026-01-04 17:25:01',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 10:20:09','2026-01-04 10:20:09',NULL);
INSERT INTO "weighing_records" VALUES(289,'29e516ea-da45-461c-bc75-a99cd154f7b6','20260104018',58,'ภัทร',NULL,'กท-423','อ้อยสด','001',0.0,4590.0,2280.0,2310.0,'2026-01-04 17:45:15','2026-01-04 17:51:56',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 10:45:15','2026-01-04 10:45:15',NULL);
INSERT INTO "weighing_records" VALUES(290,'aa1451ba-d444-4594-9fb1-1e22d805b8d7','20260104019',59,'น้อย',NULL,'ฆข-8355','อ้อยสด','001',0.0,3320.0,1400.0,1920.0,'2026-01-04 17:46:35','2026-01-04 17:59:04',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 10:46:35','2026-01-04 10:46:35',NULL);
INSERT INTO "weighing_records" VALUES(291,'72e23508-7a33-47b8-9d61-59917e2ec7ad','20260104020',31,'ม่่วน',NULL,'ฆข-2421','อ้อยสด','001',0.0,2640.0,1480.0,1160.0,'2026-01-04 17:55:51','2026-01-04 18:04:19',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 10:55:51','2026-01-04 10:55:51',NULL);
INSERT INTO "weighing_records" VALUES(292,'644994d5-0845-40be-95bb-e91f0f0a2a57','20260104021',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,5720.0,2140.0,3580.0,'2026-01-04 18:41:09','2026-01-04 18:50:09',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-04 11:41:09','2026-01-04 11:41:09',NULL);
INSERT INTO "weighing_records" VALUES(293,'cd331a2f-7863-417c-9e45-8b60858b540f','20260105001',60,'ตานง',NULL,'ฆข-6776','อ้อยสด','001',0.0,5530.0,2890.0,2640.0,'2026-01-05 09:57:20','2026-01-05 10:26:33',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 02:57:20','2026-01-05 02:57:20',NULL);
INSERT INTO "weighing_records" VALUES(294,'14faa9ca-4bf3-4f03-aa89-c6585cb98b00','20260105002',53,'เนา',NULL,'บท-1403','อ้อยสด','001',0.0,2330.0,1430.0,900.0,'2026-01-05 12:22:52','2026-01-05 12:31:58',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 05:22:52','2026-01-05 05:22:52',NULL);
INSERT INTO "weighing_records" VALUES(295,'016dd162-cf7f-432b-b413-81ebfba49fa5','20260105003',61,'นง',NULL,'ฆฃ-6776','อ้อยสด','001',0.0,5470.0,2880.0,2590.0,'2026-01-05 13:37:05','2026-01-05 13:48:17',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 06:37:05','2026-01-05 06:37:05',NULL);
INSERT INTO "weighing_records" VALUES(296,'4bd393b0-accc-4990-be9b-d6424e72f61f','20260105004',62,'ประนอม',NULL,'5811','อ้อยสด','001',0.0,4650.0,1520.0,3130.0,'2026-01-05 14:49:20','2026-01-05 15:03:19',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 07:49:20','2026-01-05 07:49:20',NULL);
INSERT INTO "weighing_records" VALUES(297,'6387eedd-3566-485c-aab3-24df100965a5','20260105005',63,'เทียม',NULL,'5680','อ้อยสด','001',0.0,2460.0,1360.0,1100.0,'2026-01-05 15:06:18','2026-01-05 15:12:15',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 08:06:18','2026-01-05 08:06:18',NULL);
INSERT INTO "weighing_records" VALUES(298,'9a858d3d-f75d-4178-8724-b9c60e6687cb','20260105006',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,4630.0,2130.0,2500.0,'2026-01-05 15:14:56','2026-01-05 15:22:43',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 08:14:56','2026-01-05 08:14:56',NULL);
INSERT INTO "weighing_records" VALUES(299,'148fcee7-5e49-48fd-90f0-8e2097480441','20260105007',64,'เนา',NULL,'บท-4403','อ้อยสด','001',0.0,2280.0,1350.0,930.0,'2026-01-05 15:51:20','2026-01-05 15:56:19',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 08:51:20','2026-01-05 08:51:20',NULL);
INSERT INTO "weighing_records" VALUES(300,'b3b2f533-e97e-4b40-9a26-683395f0493b','20260105008',23,'พร',NULL,'ณบ-9925','อ้อยสด','001',0.0,3090.0,1780.0,1310.0,'2026-01-05 16:48:29','2026-01-05 16:54:27',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 09:48:29','2026-01-05 09:48:29',NULL);
INSERT INTO "weighing_records" VALUES(301,'9a19ee86-35ab-4f91-9281-3cfc5872a943','20260105009',47,'ทองแดง',NULL,'ฆก-5399','อ้อยสด','001',0.0,4090.0,1720.0,2370.0,'2026-01-05 17:21:08','2026-01-05 17:26:53',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 10:21:08','2026-01-05 10:21:08',NULL);
INSERT INTO "weighing_records" VALUES(302,'1bb8ff19-2d26-43e7-8411-70ac744d7bd7','20260105010',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,0.0,21.0,21.0,'2026-01-05 17:28:10','2026-01-05 17:33:14',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 10:28:10','2026-01-05 10:28:10',NULL);
INSERT INTO "weighing_records" VALUES(303,'f8515434-c6b0-4a5f-bede-e89bafc8afae','20260105011',64,'เนา',NULL,'บท-4403','อ้อยสด','001',0.0,2440.0,1350.0,1090.0,'2026-01-05 17:34:56','2026-01-05 17:39:01',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 10:34:56','2026-01-05 10:34:56',NULL);
INSERT INTO "weighing_records" VALUES(304,'b29a411d-ff1d-4cd4-bef0-084203989768','20260105012',48,'ประคอง',NULL,'ฆก-3623','อ้อยสด','001',0.0,4210.0,1800.0,2410.0,'2026-01-05 17:44:11','2026-01-05 17:48:09',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 10:44:11','2026-01-05 10:44:11',NULL);
INSERT INTO "weighing_records" VALUES(305,'3051ddfe-05db-4f0f-a1e2-40d82ff438ea','20260105013',31,'ม่่วน',NULL,'ฆข-2421','อ้อยสด','001',0.0,2660.0,1480.0,1180.0,'2026-01-05 17:45:53','2026-01-05 17:53:34',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 10:45:53','2026-01-05 10:45:53',NULL);
INSERT INTO "weighing_records" VALUES(306,'73ed358c-4fce-4cc3-ad10-650658206b95','20260105014',65,'ลอง',NULL,'ฮ-5643','อ้อยสด','001',0.0,3940.0,1490.0,2450.0,'2026-01-05 17:52:17','2026-01-05 17:56:50',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 10:52:17','2026-01-05 10:52:17',NULL);
INSERT INTO "weighing_records" VALUES(307,'6ea7b783-f973-4813-b59f-7b2d3b8309e6','20260105015',58,'ภัทร',NULL,'กท-423','อ้อยสด','001',0.0,5010.0,2270.0,2740.0,'2026-01-05 17:59:13','2026-01-05 18:05:16',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 10:59:13','2026-01-05 10:59:13',NULL);
INSERT INTO "weighing_records" VALUES(308,'71fdc8c0-8c4a-4779-bac6-2da8bc24bcae','20260105016',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,4220.0,2130.0,2090.0,'2026-01-05 18:37:49','2026-01-05 18:43:36',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-05 11:37:49','2026-01-05 11:37:49',NULL);
INSERT INTO "weighing_records" VALUES(309,'4c23d2f0-ffb1-4291-ab6b-5317021d95d2','20260106001',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,4360.0,2130.0,2230.0,'2026-01-06 10:07:34','2026-01-06 10:13:41',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 03:07:34','2026-01-06 03:07:34',NULL);
INSERT INTO "weighing_records" VALUES(310,'40b9c2d0-17d1-42a5-ac78-1ffd29d7dc4d','20260106002',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,4100.0,2130.0,1970.0,'2026-01-06 11:22:29','2026-01-06 11:29:09',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 04:22:29','2026-01-06 04:22:29',NULL);
INSERT INTO "weighing_records" VALUES(311,'617361de-8dd9-4d0b-a7c8-99cc3927383e','20260106003',64,'เนา',NULL,'บท-4403','อ้อยสด','001',0.0,2520.0,1350.0,1170.0,'2026-01-06 12:12:15','2026-01-06 12:21:58',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 05:12:15','2026-01-06 05:12:15',NULL);
INSERT INTO "weighing_records" VALUES(312,'df076c0b-9956-42c3-b8bf-9e3871aead45','20260106004',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,4380.0,2130.0,2250.0,'2026-01-06 12:27:03','2026-01-06 12:32:28',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 05:27:03','2026-01-06 05:27:03',NULL);
INSERT INTO "weighing_records" VALUES(313,'f8632061-2d65-483f-9898-7a9bd07e4245','20260106005',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,4290.0,2140.0,2150.0,'2026-01-06 13:49:44','2026-01-06 13:57:33',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 06:49:44','2026-01-06 06:49:44',NULL);
INSERT INTO "weighing_records" VALUES(314,'5c9a6d5d-4022-49c9-b28b-07f730478c81','20260106006',66,'เดช',NULL,'ฆข-7241','อ้อยสด','001',0.0,3070.0,1800.0,1270.0,'2026-01-06 14:00:27','2026-01-06 14:07:29',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 07:00:27','2026-01-06 07:00:27',NULL);
INSERT INTO "weighing_records" VALUES(315,'c325e0a4-005f-4382-9c91-6575f79777ee','20260106007',67,'น้อย',NULL,'ฮ-5680','อ้อยสด','001',0.0,2230.0,1360.0,870.0,'2026-01-06 14:28:14','2026-01-06 14:33:04',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 07:28:14','2026-01-06 07:28:14',NULL);
INSERT INTO "weighing_records" VALUES(316,'954ff70a-78f8-4e04-8a58-ddfd48cdb192','20260106008',68,'เจ',NULL,'91-0529','อ้อยสด','001',0.0,25810.0,2581.0,23229.0,'2026-01-06 16:04:39','2026-01-06 16:04:45',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 09:04:39','2026-01-06 09:04:39',NULL);
INSERT INTO "weighing_records" VALUES(317,'0d88cf29-b8d7-4fb7-b940-defb9b00afa4','20260106009',68,'เจ',NULL,'91-0529','อ้อยสด','001',0.0,25810.0,25810.0,0.0,'2026-01-06 16:05:54','2026-01-06 16:06:03',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 09:05:54','2026-01-06 09:05:54',NULL);
INSERT INTO "weighing_records" VALUES(318,'0475fc88-126d-42b0-b1ca-c4ed9480c97d','20260106010',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,4640.0,2140.0,2500.0,'2026-01-06 16:32:11','2026-01-06 16:38:46',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 09:32:11','2026-01-06 09:32:11',NULL);
INSERT INTO "weighing_records" VALUES(319,'cb25aa06-6608-4c3f-aa4e-ee71667089e2','20260106011',59,'น้อย',NULL,'ฆข-8355','อ้อยสด','001',0.0,3340.0,1400.0,1940.0,'2026-01-06 16:40:29','2026-01-06 16:45:32',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 09:40:29','2026-01-06 09:40:29',NULL);
INSERT INTO "weighing_records" VALUES(320,'8358d5ac-f985-4462-8f2d-0a14f666dcc8','20260106012',69,'ตาลิ่ม',NULL,'ฮ-4601','อ้อยสด','001',0.0,3070.0,1610.0,1460.0,'2026-01-06 16:42:35','2026-01-06 16:51:11',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 09:42:35','2026-01-06 09:42:35',NULL);
INSERT INTO "weighing_records" VALUES(321,'335dbb87-a9c8-438a-a277-fdc679c3e1d5','20260106013',64,'เนา',NULL,'บท-4403','อ้อยสด','001',0.0,2380.0,1350.0,1030.0,'2026-01-06 16:50:01','2026-01-06 16:56:49',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 09:50:01','2026-01-06 09:50:01',NULL);
INSERT INTO "weighing_records" VALUES(322,'53069a5f-df5b-4427-a954-8bd870a666ab','20260106014',47,'ทองแดง',NULL,'ฆก-5399','อ้อยสด','001',0.0,4000.0,1720.0,2280.0,'2026-01-06 16:59:16','2026-01-06 17:05:09',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 09:59:16','2026-01-06 09:59:16',NULL);
INSERT INTO "weighing_records" VALUES(323,'5ae1740b-70e0-4e4c-a50a-3fe289be6c0a','20260106015',23,'พร',NULL,'ณบ-9925','อ้อยสด','001',0.0,3300.0,1780.0,1520.0,'2026-01-06 17:08:19','2026-01-06 17:13:42',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 10:08:19','2026-01-06 10:08:19',NULL);
INSERT INTO "weighing_records" VALUES(324,'63dad4d7-2870-488b-8ade-50ffa8552024','20260106016',31,'ม่่วน',NULL,'ฆข-2421','อ้อยสด','001',0.0,3010.0,1480.0,1530.0,'2026-01-06 17:23:13','2026-01-06 17:32:20',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 10:23:13','2026-01-06 10:23:13',NULL);
INSERT INTO "weighing_records" VALUES(325,'9d13e3ae-eba0-4957-ab97-379d367542af','20260106017',48,'ประคอง',NULL,'ฆก-3623','อ้อยสด','001',0.0,4590.0,1800.0,2790.0,'2026-01-06 17:45:42','2026-01-06 17:57:28',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 10:45:42','2026-01-06 10:45:42',NULL);
INSERT INTO "weighing_records" VALUES(326,'edacdc1a-b05b-4bf3-87a1-99007041939d','20260106018',65,'ลอง',NULL,'ฮ-5643','อ้อยสด','001',0.0,3670.0,1490.0,2180.0,'2026-01-06 17:53:58','2026-01-06 17:59:44',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 10:53:58','2026-01-06 10:53:58',NULL);
INSERT INTO "weighing_records" VALUES(327,'e4a66cd9-13c6-4a3f-9cb2-05176e193c2c','20260106019',58,'ภัทร',NULL,'กท-423','อ้อยสด','001',0.0,5030.0,2280.0,2750.0,'2026-01-06 18:02:51','2026-01-06 18:07:39',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 11:02:51','2026-01-06 11:02:51',NULL);
INSERT INTO "weighing_records" VALUES(328,'ce7624fe-c749-4b62-b0c0-54a261c91ccd','20260106020',52,'ล้วน',NULL,'393','อ้อยสด','001',0.0,4290.0,2140.0,2150.0,'2026-01-06 18:05:43','2026-01-06 18:16:45',0.0,0.0,0.0,0.0,0.0,0.0,'000000',0.0,0.0,0.0,NULL,NULL,NULL,'completed','not_synced',0,NULL,'2026-01-06 11:05:43','2026-01-06 11:05:43',NULL);
CREATE INDEX idx_weighing_license ON weighing_records(license_plate);
CREATE INDEX idx_weighing_ticket ON weighing_records(ticket_no);
CREATE INDEX idx_weighing_status ON weighing_records(status);
CREATE INDEX idx_weighing_created ON weighing_records(created_at);
CREATE INDEX idx_farmers_code ON farmers(farmer_code);
CREATE INDEX idx_farmer_vehicles_plate ON farmer_vehicles(license_plate);
DELETE FROM "sqlite_sequence";
INSERT INTO "sqlite_sequence" VALUES('products',3);
INSERT INTO "sqlite_sequence" VALUES('farmers',69);
INSERT INTO "sqlite_sequence" VALUES('farmer_vehicles',69);
INSERT INTO "sqlite_sequence" VALUES('weighing_records',328);
COMMIT;
