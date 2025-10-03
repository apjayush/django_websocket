import json
from channels.generic.websocket import AsyncWebsocketConsumer

class LeadConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        print(f"🔌 [WebSocket] New connection attempt from: {self.scope['client']}")
        print(f"📝 [WebSocket] Channel name: {self.channel_name}")
        
        # Add client to the "leads" group
        await self.channel_layer.group_add("leads", self.channel_name)
        print(f"✅ [WebSocket] Client added to 'leads' group")
        
        await self.accept()  # Accept the connection
        print(f"🎉 [WebSocket] Connection accepted successfully!")

    async def disconnect(self, close_code):
        print(f"❌ [WebSocket] Disconnecting client: {self.channel_name}")
        print(f"📊 [WebSocket] Close code: {close_code}")
        
        # Remove client from the group
        await self.channel_layer.group_discard("leads", self.channel_name)
        print(f"🗑️ [WebSocket] Client removed from 'leads' group")

    # This method will be called by Django signal
    async def send_lead(self, event):
        print(f"📨 [WebSocket] Received lead data to send: {event}")
        
        try:
            lead_data = event["lead"]
            print(f"🚀 [WebSocket] Sending to client: {self.channel_name}")
            print(f"📦 [WebSocket] Lead data: {lead_data}")
            
            # Send lead data to WebSocket client
            await self.send(text_data=json.dumps(lead_data))
            
            print(f"✅ [WebSocket] Lead data sent successfully!")
            
        except Exception as e:
            print(f"❌ [WebSocket] Error in send_lead: {e}")
            import traceback
            traceback.print_exc()

print("🔧 [Consumer] LeadConsumer class loaded!")