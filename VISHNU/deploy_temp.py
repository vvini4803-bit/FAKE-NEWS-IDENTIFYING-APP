import requests
import os

# Deploy to transfer.sh (temporary file hosting)
print("Uploading files to transfer.sh...")

# Upload the main HTML file
with open('index.html', 'rb') as f:
    response = requests.put('https://transfer.sh/index.html', data=f)

if response.status_code == 200:
    url = response.text.strip()
    print(f"✅ Success! Your site is live at: {url}")
    print("Note: This link expires in 14 days")
else:
    print(f"❌ Upload failed: {response.status_code}")
    print(response.text)