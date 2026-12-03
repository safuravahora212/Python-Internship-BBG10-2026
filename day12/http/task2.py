import requests

response = requests.get("https://httpbin.org/status/404")

print("Status Code:", response.status_code)

if response.status_code == 404:
    print("Error: Page Not Found!")
elif response.status_code == 200:
    print("Success!")
else:
    print("Something went wrong!")