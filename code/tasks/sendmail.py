from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string

from django.contrib.auth import get_user_model
from django.conf import settings

from celery import shared_task

@shared_task
def send_activation_email(email, otp):
    print(f"{email=} {otp=}")
    return
    # subject = "Welcome to Noghte Shop"
    # text_content = f"Your Noghte activation code is: {otp}"
    # html_content = f"""
    # <html>
    #     <body>
    #         <h1>Welcome to Noghte Shop!</h1>
    #         <p>Your activation code is:</p>
    #         <h2>{otp}</h2>
    #         <p>Please do not share this code with anyone.</p>
    #     </body>
    # </html>
    # """

    # email_msg = EmailMultiAlternatives(
    #     subject=subject,
    #     body=text_content,
    #     from_email=settings.DEFAULT_FROM_EMAIL,
    #     to=[email],
    # )

    # email_msg.attach_alternative(html_content, "text/html")

    # return email_msg.send(fail_silently=False)
