from celery import shared_task

from .services import send_welcome_email


@shared_task
def send_welcome_email_task(email, first_name):
    send_welcome_email(
        email=email,
        first_name=first_name,
    )