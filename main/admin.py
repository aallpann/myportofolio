from django.contrib import admin
from .models import Experience


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('title', 'organization', 'category', 'started_at', 'ended_at')
    search_fields = ('title', 'organization')
    list_filter = ('category',)