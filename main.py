import requests

username = "explicit-logic"

response = requests.get(f"https://api.github.com/users/{username}/repos")
my_projects = response.json()

for project in my_projects:
    print(f"Project Name: {project['name']}\nProject URL: {project['html_url']}\n")