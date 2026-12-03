import requests

def get_post_details(post_id):
    response = requests.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}")
    return response.json()

result = get_post_details(12)
print(result)