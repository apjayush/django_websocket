from django.urls import re_path
from . import consumers

print("🛣️ [Routing] WebSocket routing loaded - /ws/leads/ pattern registered")

websocket_urlpatterns = [
    re_path(r'ws/leads/$', consumers.LeadConsumer.as_asgi()),
]
