from django.contrib import admin
from .models import CelestialObject, Profile, Inquiry
@admin.register(CelestialObject)
class CelestialObjectAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "featured")
    list_filter = ("category", "featured")
    search_fields = ("name", "description")
admin.site.register(Profile)
admin.site.register(Inquiry)
