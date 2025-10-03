import os
from channels.auth import AuthMiddlewareStack
from channels.routing import ProtocolTypeRouter, URLRouter
from django.core.asgi import get_asgi_application
import leads.routing

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'leadproject.settings')

print("🚀 [ASGI] ASGI application initializing...")
print("⚙️ [ASGI] Protocol router configured for HTTP and WebSocket")

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(
        URLRouter(
            leads.routing.websocket_urlpatterns
        )
    ),
})

print("✅ [ASGI] ASGI application ready!")
