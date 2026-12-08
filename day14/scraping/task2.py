import requests
import time

urls = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/posts/2",
    "https://jsonplaceholder.typicode.com/posts/3"
]

for url in urls:
    response = requests.get(url, timeout=10)
    print(f"{url} -> Status: {response.status_code}")
    
    time.sleep(2)  # Wait exactly 2 seconds before next request
    print("Waited 2 seconds...")