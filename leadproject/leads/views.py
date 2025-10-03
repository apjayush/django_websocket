from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Lead
import json

@csrf_exempt
@require_http_methods(["GET", "OPTIONS"])
def get_leads(request):
    """Fetch all existing leads from PostgreSQL"""
    
    # Handle CORS preflight
    if request.method == "OPTIONS":
        response = JsonResponse({})
        response["Access-Control-Allow-Origin"] = "*"
        response["Access-Control-Allow-Methods"] = "GET, OPTIONS"
        response["Access-Control-Allow-Headers"] = "Content-Type"
        return response
    
    try:
        # Get all leads from database
        leads = Lead.objects.all().order_by('-date_time')
        
        leads_data = []
        for lead in leads:
            leads_data.append({
                'id': lead.id,
                'name': lead.name,
                'number': lead.contact,
                'budget': str(lead.budget),
                'interest': f"Interested in {lead.vehicle_type}",
                'location': "Mumbai",  # Default location since not in model
                'vehicleType': lead.vehicle_type,
                'createdAt': lead.date_time.isoformat()
            })
        
        response = JsonResponse({'leads': leads_data})
        response["Access-Control-Allow-Origin"] = "*"
        return response
        
    except Exception as e:
        response = JsonResponse({'error': str(e)})
        response["Access-Control-Allow-Origin"] = "*"
        return response