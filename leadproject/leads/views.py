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
                # 'location': "Mumbai",  # Default location since not in model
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
    

@csrf_exempt
@require_http_methods(["POST", "OPTIONS"])
def create_lead(request):
    """Create new lead from Rasa WhatsApp integration"""
    
    # Handle CORS preflight
    if request.method == "OPTIONS":
        response = JsonResponse({})
        response["Access-Control-Allow-Origin"] = "*"
        response["Access-Control-Allow-Methods"] = "POST, OPTIONS"
        response["Access-Control-Allow-Headers"] = "Content-Type"
        return response
    
    try:
        data = json.loads(request.body)

        print(data)
        
        # Create new lead with data from Rasa
        lead = Lead.objects.create(
            name=data.get('name', 'WhatsApp User'),
            contact=data.get('mobile_number'),  # Phone number from Rasa
            budget=data.get('budget', 0),
            vehicle_type=data.get('vehicle_type', 'Not specified'),
        )
        
        response = JsonResponse({
            'status': 'success',
            'message': 'Lead created successfully',
            'lead_id': lead.id
        }, status=201)
        response["Access-Control-Allow-Origin"] = "*"
        return response
        
    except Exception as e:
        response = JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=400)
        response["Access-Control-Allow-Origin"] = "*"
        return response