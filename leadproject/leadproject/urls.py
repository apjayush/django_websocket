from django.contrib import admin
from django.urls import path
from leads.views import get_leads

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/leads/', get_leads, name='get-leads'),  # Simple data fetch endpoint
]