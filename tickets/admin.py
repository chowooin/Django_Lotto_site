from django.contrib import admin
from .models import Ticket, Draw

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("id","user","round_no","numbers","purchase_type","price","created_at")
    list_filter = ("round_no","purchase_type","created_at")
    search_fields = ("user__username","numbers")

@admin.register(Draw)
class DrawAdmin(admin.ModelAdmin):
    list_display = ("round_no","numbers","bonus","draw_date")
    search_fields = ("round_no",)

