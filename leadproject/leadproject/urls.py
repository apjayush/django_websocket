from django.contrib import admin
from django.urls import path
from leads.views import get_leads,create_lead

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/leads/', get_leads, name='get-leads'),
     path('api/leads/create/', create_lead, name='create_lead'),  # Simple data fetch endpoint
]