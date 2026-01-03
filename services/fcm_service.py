# services/fcm_service.py
import requests

FCM_SERVER_KEY = "your-firebase-server-key-here"

def send_fcm_notification(token, title, body):
    url = "https://fcm.googleapis.com/fcm/send"
    headers = {
        "Authorization": f"key={FCM_SERVER_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "to": token,
        "notification": {"title": title, "body": body}
    }
    requests.post(url, headers=headers, json=data)
