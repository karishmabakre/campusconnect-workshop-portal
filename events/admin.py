
from django.contrib import admin
from .models import Workshop, Profile


@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'speaker_name',
        'session_date',
        'venue',
        'seat_limit',
    )

    search_fields = ('title', 'speaker_name')

    list_filter = ('session_date', 'venue')


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'image')
