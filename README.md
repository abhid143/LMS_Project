# LMS Project (Django + DRF)

## Setup
1. Create venv & activate
2. pip install -r requirements.txt
3. python manage.py makemigrations
4. python manage.py migrate
5. python manage.py createsuperuser
6. python manage.py runserver

## Notes
- Set env vars for RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET for payments.
- For production, configure S3 via django-storages and set DEBUG=False.
