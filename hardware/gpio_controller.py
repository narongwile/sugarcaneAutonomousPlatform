# hardware/gpio_controller.py
import asyncio
import aiohttp

class ESP32RelayController:
    def __init__(self, esp32_ip='192.168.1.100'):
        self.esp32_ip = esp32_ip
        self.base_url = f"http://{esp32_ip}"
        
    async def set_traffic_light(self, color: str):
        """Control traffic light - 'red' or 'green'"""
        endpoint = f"{self.base_url}/api/traffic"
        payload = {'color': color}
        
        async with aiohttp.ClientSession() as session:
            async with session.post(endpoint, json=payload) as response:
                return response.status == 200
    
    async def open_barrier(self):
        """Open barrier gate"""
        await self.control_relay('barrier', 'open')
        await asyncio.sleep(5)  # Keep open for 5 seconds
        
    async def close_barrier(self):
        """Close barrier gate"""
        await self.control_relay('barrier', 'close')
    
    async def control_relay(self, device: str, action: str):
        endpoint = f"{self.base_url}/api/relay"
        payload = {'device': device, 'action': action}
        
        async with aiohttp.ClientSession() as session:
            async with session.post(endpoint, json=payload) as response:
                return response.status == 200

# ESP32 Firmware (Arduino/PlatformIO)
"""
#include <WiFi.h>
#include <WebServer.h>

#define RED_LIGHT_PIN 25
#define GREEN_LIGHT_PIN 26
#define BARRIER_PIN 27

WebServer server(80);

void setup() {
  pinMode(RED_LIGHT_PIN, OUTPUT);
  pinMode(GREEN_LIGHT_PIN, OUTPUT);
  pinMode(BARRIER_PIN, OUTPUT);
  
  WiFi.begin("SSID", "PASSWORD");
  
  server.on("/api/traffic", HTTP_POST, handleTrafficLight);
  server.on("/api/relay", HTTP_POST, handleRelay);
  server.begin();
}

void handleTrafficLight() {
  String color = server.arg("color");
  
  if (color == "red") {
    digitalWrite(RED_LIGHT_PIN, HIGH);
    digitalWrite(GREEN_LIGHT_PIN, LOW);
  } else if (color == "green") {
    digitalWrite(RED_LIGHT_PIN, LOW);
    digitalWrite(GREEN_LIGHT_PIN, HIGH);
  }
  
  server.send(200, "application/json", "{\"status\":\"ok\"}");
}
"""