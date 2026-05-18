import requests

user_message = "Can you tell me about black holes in 3 - 4 lines"

request_message = {
    "message": user_message
}

url = "http://localhost:5678/webhook-test/6248b35d-0200-415e-acec-59db52d7e482"

response = requests.post(url, json=request_message)

print("Status:", response.status_code)
print("Response:", response.text)

print(response.json()[0]['output'])