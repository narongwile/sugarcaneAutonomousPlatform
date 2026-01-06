# integrations/line_notify.py
import aiohttp

class LineNotificationService:
    def __init__(self, line_notify_token):
        self.token = line_notify_token
        self.api_url = "https://notify-api.line.me/api/notify"
        
    async def send_weighing_notification(self, farmer_line_id, weighing_data):
        """Send weighing result to farmer via LINE"""
        message = self.format_weighing_message(weighing_data)
        
        headers = {
            'Authorization': f'Bearer {self.token}',
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        
        payload = {'message': message}
        
        async with aiohttp.ClientSession() as session:
            async with session.post(
                self.api_url, 
                headers=headers, 
                data=payload
            ) as response:
                return response.status == 200
    
    def format_weighing_message(self, data):
        if data['record_type'] == 'first':
            return f"""
🚜 แจ้งผลการชั่งอ้อย - รอบที่ 1

ทะเบียนรถ: {data['license_plate']}
น้ำหนัก: {data['first_weight']:,.2f} kg
วันที่: {data['timestamp']}

⚠️ กรุณานำรถกลับมาชั่งอีกครั้ง (รอบที่ 2)
เพื่อคำนวณน้ำหนักสุทธิของอ้อย
            """
        else:
            return f"""
✅ แจ้งผลการชั่งอ้อย - เสร็จสมบูรณ์

ทะเบียนรถ: {data['license_plate']}
น้ำหนักรอบ 1: {data['first_weight']:,.2f} kg
น้ำหนักรอบ 2: {data['second_weight']:,.2f} kg
น้ำหนักสุทธิ: {data['net_weight']:,.2f} kg

💰 ราคารับซื้อ: {data.get('price', 'ติดต่อเจ้าหน้าที่')}

ขอบคุณที่ส่งอ้อยมาขาย! 🌾
            """