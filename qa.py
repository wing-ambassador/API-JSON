import requests

url = 'https://jsonplaceholder.typicode.com/posts'
response = requests.get(url, timeout=5)
data = response.json()

with open('posts.txt', 'w', encoding='utf-8') as file:
    for post in data:
        file.write(f"• {post['title']}\n")