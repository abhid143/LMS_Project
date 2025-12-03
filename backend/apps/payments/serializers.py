from rest_framework import serializers
from .models import Payment

class CreateOrderSerializer(serializers.Serializer):
    course_id = serializers.IntegerField()

class PaymentVerifySerializer(serializers.Serializer):
    razorpay_order_id = serializers.CharField()
    razorpay_payment_id = serializers.CharField()
    razorpay_signature = serializers.CharField()
    course_id = serializers.IntegerField()
