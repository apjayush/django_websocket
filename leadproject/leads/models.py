from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver

class Lead(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=50)
    budget = models.DecimalField(max_digits=12, decimal_places=2)
    vehicle_type = models.CharField(max_length=50)
    date_time = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        print(f"💾 [Model] Lead.save() called for: {self.name}")
        print(f"🔍 [Model] Is this a new lead? {self.pk is None}")
        result = super().save(*args, **kwargs)
        print(f"✅ [Model] Lead saved with ID: {self.pk}")
        return result

    def __str__(self):
        return f"{self.name} - {self.vehicle_type}"

    class Meta:
        managed = True
        db_table = 'leads'

# Signal handler directly in models.py to ensure it's loaded
@receiver(post_save, sender=Lead)
def lead_created_signal(sender, instance, created, **kwargs):
    print("🎯 [SIGNAL] post_save signal triggered!")
    print(f"🆕 [SIGNAL] Created: {created}")
    print(f"🆔 [SIGNAL] Lead ID: {instance.id}")
    
    if created:
        print("✨ [SIGNAL] New lead created, sending to WebSocket...")
        
        from channels.layers import get_channel_layer
        from asgiref.sync import async_to_sync
        
        channel_layer = get_channel_layer()
        print(f"📡 [SIGNAL] Got channel layer: {channel_layer}")
        
        lead_data = {
            'id': instance.id,
            'name': instance.name,
            'contact': instance.contact,
            'budget': str(instance.budget),
            'vehicle_type': instance.vehicle_type,
            'date_time': instance.date_time.isoformat(),
        }
        
        print(f"📦 [SIGNAL] Lead data: {lead_data}")
        print(f"🎯 [SIGNAL] Sending to group 'leads'...")
        
        try:
            async_to_sync(channel_layer.group_send)(
                "leads",  # Group name
                {
                    "type": "send_lead",  # This calls send_lead method in consumer
                    "lead": lead_data
                }
            )
            print("🚀 [SIGNAL] Message sent to WebSocket!")
        except Exception as e:
            print(f"❌ [SIGNAL] Error sending message: {e}")
    else:
        print("♻️ [SIGNAL] This is an update, not creating WebSocket message")

print("✅ [MODELS] Signal registered in models.py!")