# from django.db.models.signals import post_save
# from django.dispatch import receiver
# from channels.layers import get_channel_layer
# from asgiref.sync import async_to_sync
# from .models import Lead
# import json

# print("🔧 [Signals] Signals module loaded!")

# @receiver(post_save, sender=Lead)
# def lead_created(sender, instance, created, **kwargs):
#     print("🎯 [Signal] post_save signal triggered!")
#     print(f"📊 [Signal] Sender: {sender}")
#     print(f"🆔 [Signal] Instance: {instance}")
#     print(f"🆕 [Signal] Created: {created}")
    
#     if created:
#         print("✨ [Signal] This is a new lead, sending to WebSocket...")
#         channel_layer = get_channel_layer()
        
#         lead_data = {
#             'id': instance.id,
#             'name': instance.name,
#             'contact': instance.contact,
#             'budget': str(instance.budget),
#             'vehicle_type': instance.vehicle_type,
#             'date_time': instance.date_time.isoformat(),
#         }
        
#         print(f"📦 [Signal] Lead data prepared: {lead_data}")
        
#         async_to_sync(channel_layer.group_send)(
#             "leads",
#             {
#                 "type": "send_lead",
#                 "lead": lead_data
#             }
#         )
#         print("🚀 [Signal] Message sent to channel layer!")
#     else:
#         print("♻️ [Signal] This is an update, not sending to WebSocket")

# print("✅ [Signals] Signal handler registered!")