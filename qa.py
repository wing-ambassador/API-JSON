import requests

space = '-'
def enter(space):
    result = space * 25
    print(result)

# 1
url = 'https://jsonplaceholder.typicode.com/posts/1'
responce = requests.get(url, timeout=5)
print(f"Статус: {responce.status_code}")
enter(space)

# 2
data = responce.json()
print(f"Заголовок: {data['title']}")
enter(space)

# 3
data = {"user": {"name": "Олег", "age": 30}}
print(f"Имя: {data['user']['name']}")
enter(space)

# 4 (получается {'id': 2} , забыл как просто 2 вывести)
data = {"orders": [{"id": 1}, {"id": 2}]}
print(f"ID: {data['orders'][1]}")
enter(space)

# 5
url = 'https://jsonplaceholder.typicode.com/posts'
response = requests.get(url, timeout=5)
data = response.json()
print(f"Количество постов: {len(data)}")
enter(space)

# 6
print(f"Последний пост: {data[-1]['title']}")
enter(space)

# 7
url = 'https://jsonplaceholder.typicode.com/users/1'
response = requests.get(url, timeout=5)
data = response.json()
print(f"Почта: {data['email']}")
enter(space)

# 8
print(f"Комания: {data['company']['name']}")
enter(space)

# 9
data = {"status": "ok", "data": {"items": [10, 20, 30]}}
total = 0
for nums in data['data']['items']:
    total = total + nums
print(f"Сумма элементов: {total}")
enter(space)

# 10
url = 'https://jsonplaceholder.typicode.com/posts'
response = requests.get(url, timeout=5)
data = response.json()
for name in data[:3]:
    print(f"• {name['title']}")
enter(space)