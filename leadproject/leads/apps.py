from django.apps import AppConfig

class LeadsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'leads'

    def ready(self):
        print("🚀 [Apps] LeadsConfig.ready() called - importing signals...")
        import leads.signals  # ensures signals are registered
        print("✅ [Apps] Signals imported successfully!")