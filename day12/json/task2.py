import requests

response = requests.get("https://jsonplaceholder.typicode.com/users/5")
user = response.json()

print("Name:", user["name"])
print("Company Name:", user["company"]["name"])