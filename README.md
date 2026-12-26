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
## Question 2: Docker Basics

### Objective

To understand basic Docker commands and manage
the lifecycle of an Nginx container.

### 1. Docker Version and System Information

```bash
docker version
docker info
```

![Docker Information](screenshots/q2-docker-info.png)

### 2. Run an Nginx Container

```bash
docker run -d --name web-test -p 8081:80 nginx
```

The Nginx container runs in the background and
can be accessed at http://localhost:8081.

![Nginx Running](screenshots/q2-nginx-running.png)

### 3. List Containers

```bash
docker ps
docker ps -a
```

![Container List](screenshots/q2-container-list.png)

### 4. View Container Logs

```bash
docker logs web-test
```

![Container Logs](screenshots/q2-container-logs.png)

### 5. Access the Container Shell

```bash
docker exec -it web-test /bin/sh
pwd
ls
hostname
cat /etc/os-release
exit
```

![Container Shell](screenshots/q2-container-shell.png)

### 6. Inspect Container IP Address

```bash
docker inspect web-test
docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' web-test
```

![Container IP](screenshots/q2-container-ip.png)

### 7. Stop, Restart and Remove the Container

```bash
docker stop web-test
docker ps -a
docker start web-test
docker restart web-test
docker ps
docker stop web-test
docker rm web-test
docker ps -a
```

![Container Removal](screenshots/q2-container-removal.png)

### 8. Difference Between an Image and a Container

A Docker image is a read-only template containing
the application, dependencies and configurations
required to run it. A container is an instance
created from an image that can be started, stopped
and removed. Multiple containers can be created
from the same image. Removing a container does not
remove its original image.

---
