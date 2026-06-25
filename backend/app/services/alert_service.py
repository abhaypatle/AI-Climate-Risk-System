def send_sms(phone: str, message: str) -> dict:
    return {
        "channel": "sms",
        "phone": phone,
        "message": message,
        "status": "sent-demo"
    }

def send_whatsapp(phone: str, message: str) -> dict:
    return {
        "channel": "whatsapp",
        "phone": phone,
        "message": message,
        "status": "sent-demo"
    }
