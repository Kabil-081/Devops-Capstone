# 231001081 - Kabil R S - DevOps Capstone Project

## Initial Setup

### 1. Create project directory

```bash
mkdir Devops-Capstone
cd Devops-Capstone
```

### 2. Create starter files

```bash
touch app.py requirements.txt
```

### 3. Contents of app.py

```python
import os
from flask import Flask

app = Flask(__name__)

DATA_FILE = os.path.join(os.getenv("DATA_DIR", "/data"), "visits.txt")

@app.route("/")
def hello():
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

    count = 0

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            count = int(f.read() or 0)

    count += 1

    with open(DATA_FILE, "w") as f:
        f.write(str(count))

    greeting = os.getenv("GREETING", "Hello from Python")

    return f"{greeting}! Visits: {count}\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

### 4. Contents of requirements.txt

```text
flask
```
### 5. Initial Setup Screenshots

![Initial Setup 1](screenshots/initial-setup-1.png)

![Initial Setup 2](screenshots/initial-setup-2.png)

---
---

## Question 1: Jira Project Planning

### Objective

To plan and track the DevOps project using Jira Scrum,
an epic, user stories and sprint management.

### 1. Backlog Screenshot with Six User Stories

![Backlog](screenshots/q1-backlog.png)

### 2. Board Screenshot Before Completion

![Board Before Completion](screenshots/q1-board-before-completion.png)

### 3. Board Screenshot After Completion

![Board After Completion](screenshots/q1-board-after-completion.png)

---
