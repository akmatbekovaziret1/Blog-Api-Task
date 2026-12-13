from django.core.mail import send_mail


def send_welcome_email(email, first_name):
    return send_mail(
        subject="Welcome to Blog API!",
        message=(
            f"Hello, {first_name or 'there'}!\n\n"
            "Thank you for registering on our blog."
        ),
        from_email=None,
        recipient_list=[email],
        fail_silently=False,
    )