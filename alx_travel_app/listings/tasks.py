from __future__ import absolute_import, unicode_literals
from celery import shared_task
from django.core.mail import send_mail
from alx_travel_app.settings import EMAIL_HOST_USER

@shared_task
def send_booking_confirmation_email(booking_id, user_email):
    """
    Sends a booking confirmation email to the user.
    """
    subject = 'Booking Confirmation'
    message = f'Thank you for your booking! Your booking ID is {booking_id}.'
    from_email = EMAIL_HOST_USER
    recipient_list = [user_email]
    send_mail(subject, message, from_email, recipient_list)