# Module 13 - Programming with Python

This repository contains a demo project created as part of my **DevOps studies** in the [TechWorld with Nana – DevOps Bootcamp](https://www.techworld-with-nana.com/devops-bootcamp).

**Demo Project:** API Request to GitHub

**Technologies used:** Python, PyCharm, Git

**Project Description:**

- Write an application that talks to an API of an external application (GitHub) and lists all the public GitHub repositories for a specified user

---

## Prerequisites

1. **Install Python**

Download from [python.org/downloads](https://www.python.org/downloads/), then verify the installation:

```sh
python3 --version
```

2. **Install `uv`**

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh

# Verify
uv --version
```

3. **Install an IDE:** [PyCharm](https://www.jetbrains.com/pycharm/download/)

4. **Create the virtual environment & install dependencies**

```sh
uv sync
```
---

## Overview

The application [main.py](./main.py) uses the [`requests`](https://pypi.org/project/requests/) library to call the public GitHub REST API endpoint:

```
GET https://api.github.com/users/{username}/repos
```

It parses the JSON response and prints each repository's **name** and **URL** to the console.

### Configuration

The target GitHub user is set via the `username` variable in [main.py:3](./main.py#L3):

```python
username = "explicit-logic"
```

Change this value to list repositories for any other GitHub account.

### Run the Application

```sh
uv run main.py
```

---

## Result
![](./images/result.png)
