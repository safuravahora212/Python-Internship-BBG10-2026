import requests

url = input("Website URL lakho: ")

try:
    response = requests.get(url)
    
    if response.status_code == 200:
        print("Website is Online")
    else:
        print("Website is Offline")

except:
    print("Website is Offline")