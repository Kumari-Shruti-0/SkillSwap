from django.contrib import admin
from .models import Browseskills
# Register your models here.
class BrowseskillsAdmin(admin.ModelAdmin):
    list_display = ["skills_title", "skills_description","skills_location","skills_mode","skills_timing","skills_requirements"]

admin.site.register(Browseskills, BrowseskillsAdmin)