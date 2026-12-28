import requests

url = "http://127.0.0.1:5001/api/beneficiaries/"

headers = {
    "Authorization": "Bearer demo-token-123"
}

resp = requests.delete(url+"1", headers=headers)

print("Status Code:", resp.status_code)
print("Response:", resp.text)



