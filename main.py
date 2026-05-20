
import requests
from datetime import datetime

# Discord webhook URL
WEBHOOK_URL = "https://discord.com/api/webhooks/1506632142392918106/WjdVRogB8WpT4wPDuOCpXqnm831xomXcqTOc2NSdpaqmvbiFX8r0-o3EX-43i-XV6Y7X"

# Example Instagram-style message
message = {
    "content": f"📸 New Instagram update from E³UDRES!\n\nCheck the latest news on Instagram:\nhttps://www.instagram.com/eudres_european_university/\n\n⏰ Sent automatically at {datetime.now().strftime('%H:%M:%S')}"
}

# Send message to Discord
response = requests.post(WEBHOOK_URL, json=message)

# Confirmation
if response.status_code == 204:
    print("Message sent successfully!")
else:
    print("Error sending message.")
