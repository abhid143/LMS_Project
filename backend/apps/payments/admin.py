from django.contrib import admin
from .models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("id","user","course","amount","success","created_at")
    search_fields = ("user__username", "course__title", "razorpay_order_id")
