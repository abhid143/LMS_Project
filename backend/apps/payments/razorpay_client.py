import razorpay
from django.conf import settings

client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

def create_order(amount_in_rupees, currency="INR", receipt=None, notes=None):
    amount_paise = int(float(amount_in_rupees) * 100)
    data = {"amount": amount_paise, "currency": currency, "receipt": receipt or "receipt_1", "notes": notes or {}}
    return client.order.create(data=data)

def verify_payment_signature(data):
    # raises if invalid
    return client.utility.verify_payment_signature(data)
