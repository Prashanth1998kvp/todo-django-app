def send_sms(mobile, message):
    from twilio.rest import Client
    from django.conf import settings

    client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
    try:
        message = client.messages.create(
            body=message,
            from_=settings.TWILIO_PHONE_NUMBER.strip(),
            to=mobile
        )
        print("SMS sent successfully:", message.sid)
    except Exception as e:
        print("Twilio error:", e)