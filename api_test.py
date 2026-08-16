import requests
import json
from datetime import datetime

def main():
    url = "http://localhost:8000/contacts"
    current_datetime = datetime.now().isoformat()
    body = {
        "id": 1,
        "name": "山田",
        "email": "yamada@example.com",
        "url": "https://yamada.com",
        "gender": 1,
        "message": "お問い合わせ内容",
        "is_enabled": True,
        "created_at": current_datetime
    }

    res = requests.post(url, json.dumps(body))
    print(res.json())

if __name__ == "__main__":
    main()