from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status
from .razorpay_client import create_order, verify_payment_signature
from .serializers import CreateOrderSerializer, PaymentVerifySerializer
from apps.courses.models import Course
from .models import Payment
from apps.progress.models import Enrollment

class CreateRazorpayOrderView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        serializer = CreateOrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        course_id = serializer.validated_data["course_id"]
        course = Course.objects.get(pk=course_id)
        order = create_order(course.price, receipt=f"course_{course_id}_user_{request.user.id}")
        payment = Payment.objects.create(user=request.user, course=course, razorpay_order_id=order["id"], amount=course.price)
        return Response({"order": order, "payment_id": payment.id})

class VerifyRazorpayPaymentView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = PaymentVerifySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        try:
            verify_payment_signature({
                "razorpay_order_id": data["razorpay_order_id"],
                "razorpay_payment_id": data["razorpay_payment_id"],
                "razorpay_signature": data["razorpay_signature"]
            })
        except Exception as e:
            return Response({"detail": "signature verification failed", "error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        payment = Payment.objects.filter(razorpay_order_id=data["razorpay_order_id"], course_id=data["course_id"]).first()
        if payment:
            payment.razorpay_payment_id = data["razorpay_payment_id"]
            payment.razorpay_signature = data["razorpay_signature"]
            payment.success = True
            payment.save()
            Enrollment.objects.get_or_create(user=payment.user, course=payment.course)
            return Response({"detail":"Payment verified and enrolled."})
        return Response({"detail":"Payment record not found."}, status=status.HTTP_404_NOT_FOUND)
