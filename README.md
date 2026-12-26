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

### 3. Contents of `app.py`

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

### 4. Contents of `requirements.txt`

```text
flask
```
### 5. Initial Setup Screenshots

![Initial Setup 1](screenshots/initial-setup-1.png)

![Initial Setup 2](screenshots/initial-setup-2.png)

---

## Question 1: Jira Project Planning

### Objective

To plan and track the DevOps project using Jira Scrum, an epic, user stories and sprint management.

### 1. Backlog Screenshot with Six User Stories

![Backlog](screenshots/q1-backlog.png)

### 2. Board Screenshot Before Completion

![Board Before Completion](screenshots/q1-board-before-completion.png)

### 3. Board Screenshot After Completion

![Board After Completion](screenshots/q1-board-after-completion.png)

---
## Question 2: Docker Basics

### Objective

To understand basic Docker commands and manage the lifecycle of an Nginx container.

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

The Nginx container runs in the background and can be accessed at http://localhost:8081.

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

A Docker image is a read-only template containing the application, dependencies and configurations required to run it. A container is an instance created from an image that can be started, stopped and removed. Multiple containers can be created from the same image. Removing a container does not remove its original image.

---
## Question 3: Docker Pull

### 1. Pull Python Slim and Nginx Alpine Images

```bash
docker pull python:3.12-slim
docker pull nginx:alpine
```

### 2. Pull Python Image and Compare Sizes

```bash
docker pull python:3.12
docker images
```

![Image List](screenshots/q3-image-list.png)

The standard Python image is larger because it contains additional system packages and development tools. The slim image contains fewer packages, reducing its size and download time.

### 3. Display Digest and Pull Image by Digest

```bash
docker images --digests python
DIGEST=$(docker image inspect --format='{{index .RepoDigests 0}}' python:3.12-slim)
echo "$DIGEST"
docker pull "$DIGEST"
```

![Image Digest](screenshots/q3-image-digest.png)

### 4. Risks of Using the Latest Tag in Production

Using the latest tag in production is risky because it can point to a different image whenever a new version is published. This can cause compatibility issues, unexpected failures and inconsistent deployments. Using specific version tags or image digests provides better control and consistency.

---
## Question 4: Docker Image

### 1. Create Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

RUN useradd -m appuser && \
    mkdir -p /data && \
    chown -R appuser:appuser /data

USER appuser

EXPOSE 5000

CMD ["python", "app.py"]
```

### 2. Dependency Layer Caching

```dockerfile
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
```

The requirements file is copied and installed before the application code. This allows Docker to reuse the dependency layer when only the application code is modified.

### 3. Run as a Non-Root User

```dockerfile
RUN useradd -m appuser && \
    mkdir -p /data && \
    chown -R appuser:appuser /data

USER appuser
```

A non-root user named appuser is created and given ownership of the /data directory. This allows the application to store visit counts without running with root privileges.

### 4. Create .dockerignore

```text
.git
.gitignore
README.md
screenshots/
__pycache__/
*.pyc
.venv/
venv/
.env
```

The .dockerignore file excludes unnecessary files from the Docker build context.

### 5. Build and Run hello-app:v1

```bash
docker build --progress=plain -t hello-app:v1 .
docker run -d --name hello-v1 -p 5000:5000 hello-app:v1
curl http://localhost:5000
curl http://localhost:5000

docker exec hello-v1 whoami
docker exec hello-v1 ls -ld /data
docker exec hello-v1 cat /data/visits.txt
```

![Build V1](screenshots/q4-build-v1.png)

![Application V1](screenshots/q4-app-v1.png)

### 6. Build hello-app:v2 and Verify Layer Caching

The default greeting in `app.py` was changed to:

```python
greeting = os.getenv("GREETING", "Hello from DevOps")
```

```bash
docker build --progress=plain -t hello-app:v2 .
```

![Cached Layers](screenshots/q4-build-v2-cache.png)

The requirements and dependency installation layers were reused from the cache because `requirements.txt` was not modified.

```bash
docker history hello-app:v2
```

![Docker History](screenshots/q4-docker-history.png)

```bash
docker stop hello-v1
docker rm hello-v1
docker run -d --name hello-v2 -p 5000:5000 hello-app:v2
curl http://localhost:5000
```

![Application V2](screenshots/q4-app-v2.png)

```bash
docker stop hello-v2
docker rm hello-v2
```

### 7. Tag and Push Image to Docker Hub

```bash
docker login
docker tag hello-app:v2 kabilrs/hello-app:v2
docker push kabilrs/hello-app:v2
```

![Docker Hub](screenshots/q4-dockerhub.png)

**Docker Hub Repository:** [hello-app](https://hub.docker.com/repository/docker/kabilrs/hello-app/general)

---
## Question 5: Docker Volume

### 1. Create a Named Volume

```bash
docker volume create hello-data
docker volume ls
docker volume inspect hello-data
```

![Volume Inspection](screenshots/q5-volume-inspect.png)

A named volume called hello-data was created to store the application's visit count.

### 2. Run Application with Named Volume

```bash
docker run -d --name hello-vol1 -p 5000:5000 -v hello-data:/data hello-app:v2

curl http://localhost:5000
curl http://localhost:5000
curl http://localhost:5000
curl http://localhost:5000
curl http://localhost:5000
```

![Before Container Removal](screenshots/q5-before-removal.png)

The named volume was mounted at /data and the application was accessed five times to store the visit count.

### 3. Verify Data Persistence

```bash
docker stop hello-vol1
docker rm hello-vol1

docker run -d --name hello-vol2 -p 5000:5000 -v hello-data:/data hello-app:v2

curl http://localhost:5000
curl http://localhost:5000
```

![After Container Removal](screenshots/q5-after-removal.png)

Even after removing the original container, the visit count continued because the data was stored in the named volume.

```bash
docker stop hello-vol2
docker rm hello-vol2
```

### 4. Demonstrate Bind Mount

```bash
echo "Original content from host" > bind-test.txt

docker run -d --name bind-test -v "$(pwd):/project" python:3.12-slim sleep infinity

docker exec bind-test cat /project/bind-test.txt

echo "Updated content by Kabil R S" > bind-test.txt

docker exec bind-test cat /project/bind-test.txt
```

![Bind Mount](screenshots/q5-bind-mount.png)

The project directory was mounted inside the container. Changes made to the file on the host were immediately visible inside the container.

```bash
docker stop bind-test
docker rm bind-test
```

### 5. Named Volume vs Bind Mount

A named volume is managed by Docker and keeps application data even after a container is removed. A bind mount uses a directory or file from the host, so changes on the host are visible inside the container. Named volumes are useful for persistent data, while bind mounts are useful for development and file sharing.

---
## Question 6: Docker Network

### 1. Create a Bridge Network

```bash
docker network create --driver bridge hello-net
docker network ls
```

A custom bridge network called hello-net was created to allow containers to communicate with each other.

### 2. Run the First Container

```bash
docker run -d --name web1 --network hello-net hello-app:v2
docker ps
```

The web1 container was connected to hello-net without publishing any port to the host machine.

### 3. Run the Second Container and Test Communication

```bash
docker run -d --name web2 --network hello-net hello-app:v2

docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"
```

![Custom Network Communication](screenshots/q6-custom-network.png)

The web2 container successfully communicated with web1 using its container name. This was possible because the custom bridge network provides automatic DNS resolution.

### 4. Test Communication on the Default Bridge Network

The custom network was inspected before disconnecting the containers to record their IP addresses.

```bash
docker network inspect hello-net

docker network disconnect hello-net web1
docker network disconnect hello-net web2

docker network connect bridge web1
docker network connect bridge web2

docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"
```

![Default Network Communication](screenshots/q6-default-network.png)

The request failed because the default bridge network does not automatically resolve container names. Unlike the custom bridge network, containers on the default bridge network can communicate using IP addresses but cannot automatically identify each other using their names.

### 5. Inspect Network and Identify IP Addresses

To inspect the containers after the default bridge test, reconnect them to the custom network first.

```bash
docker network disconnect bridge web1
docker network disconnect bridge web2
docker network connect hello-net web1
docker network connect hello-net web2
docker network inspect hello-net
```

![Network Inspection](screenshots/q6-network-inspect.png)

The network inspection was used to identify the IP addresses of both containers while connected to hello-net.

- web1 IP address: 172.21.0.2/16
- web2 IP address: 172.21.0.3/16

Each container receives its own IP address when connected to the network.

```bash
docker stop web1 web2
docker rm web1 web2
```

---
## Question 7: Docker Compose

### 1. Create Docker Compose File

```yaml
services:
  web1:
    build: .
    ports:
      - "5000:5000"
    volumes:
      - hello-data:/data
    networks:
      - hello-net
    environment:
      GREETING: ${GREETING}
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:5000')"]
      interval: 10s
      timeout: 5s
      retries: 3
      start_period: 5s

  web2:
    build: .
    ports:
      - "5003:5000"
    volumes:
      - hello-data:/data
    networks:
      - hello-net
    environment:
      GREETING: ${GREETING}
    depends_on:
      web1:
        condition: service_healthy

volumes:
  hello-data:

networks:
  hello-net:
    driver: bridge
```

Two services named web1 and web2 were configured using the same Dockerfile.

### 2. Publish Services on Different Ports

Web1 was published on host port 5000 and web2 was published on host port 5003. Both applications run internally on port 5000.

### 3. Configure Shared Volume, Network and Environment

The .env file contains:

```dotenv
GREETING="Hello from Docker Compose"
```

Both services share a named volume mounted at /data and are connected to the same custom bridge network. The greeting value is obtained from the .env file. The shared volume allows both services to access the same visit count.

### 4. Configure Health Check and Service Dependency

A health check was added to web1 using Python's urllib module. Web2 waits until web1 becomes healthy before starting.

The health check also increases the visit count because it accesses the application's home page.

### 5. Start, Test and Stop the Compose Stack

```bash
docker compose config
docker compose up -d --build
docker compose ps
```

![Compose Status](screenshots/q7-compose-ps.png)

```bash
docker compose logs
```

![Compose Logs](screenshots/q7-compose-logs.png)

```bash
curl http://localhost:5000
curl http://localhost:5003
```

![Service Responses](screenshots/q7-service-responses.png)

Both services responded successfully with the configured greeting and shared visit count.

```bash
docker compose down
docker volume ls
```

![Compose Down](screenshots/q7-compose-down.png)

The Compose stack was stopped and removed without deleting the named volume. The stored application data remains available for future use.

---
## Question 8: Kubernetes on Minikube

### 1. Start Minikube with Docker Driver

```bash
minikube start --driver=docker
minikube status
```

![Minikube Startup](screenshots/q8-minikube-start.png)

Minikube was started using the Docker driver to create a local Kubernetes cluster.

### 2. Display Cluster Information, Nodes and System Pods

```bash
kubectl cluster-info
kubectl get nodes
kubectl get pods -n kube-system
```

![Cluster Information](screenshots/q8-cluster-info.png)

The cluster information, available nodes and Kubernetes system pods were displayed to verify that the cluster was running properly.

### 3. Create a Namespace

```bash
kubectl create namespace capstone
kubectl get namespaces
kubectl config set-context --current --namespace=capstone
kubectl config view --minify -o jsonpath='{..namespace}'
echo
```

![Namespace Creation](screenshots/q8-namespace.png)

A namespace called capstone was created to organize the application resources for Questions 9 and 10.

### 4. Load Docker Image into Minikube

```bash
docker images hello-app
minikube image load hello-app:v2
minikube image ls | grep hello-app
```

![Image Loading](screenshots/q8-image-load.png)

The hello-app:v2 image created earlier was loaded into Minikube so that Kubernetes can use it for application deployment.

### 5. Roles of Kubernetes Components

- **API Server:** Receives Kubernetes requests and acts as the main communication point for the cluster.

- **Scheduler:** Selects a suitable node for newly created pods based on available resources and requirements.

- **etcd:** Stores the configuration and current state of the Kubernetes cluster.

- **Kubelet:** Runs on each node and ensures that the assigned pod containers are running correctly.

---
## Question 9: Kubernetes Containers

### 1. Create a Deployment with Two Replicas

The `deployment.yaml` file was created using hello-app:v2 with two replicas and imagePullPolicy set to IfNotPresent.

```bash
kubectl apply -f deployment.yaml
kubectl rollout status deployment/hello-app -n capstone
kubectl get pods -n capstone
```

![Two Replicas](screenshots/q9-two-replicas.png)

Two application pods were successfully created inside the capstone namespace.

### 2. Configure Resource Requests, Limits and Probes

The CPU request was set to 100m and the limit was set to 250m. The memory request was set to 64Mi and the limit was set to 128Mi.

The readiness probe checks whether the application is ready to receive requests, while the liveness probe checks whether the application is running properly.

Both probes access the / endpoint. Each probe increases the visit count because the application increments the count whenever the endpoint is accessed.

### 3. Create a NodePort Service

The `service.yaml` file was created with the NodePort service type and node port 30080.

```bash
kubectl apply -f service.yaml
kubectl get services -n capstone
minikube service hello-service -n capstone --url
```

The URL returned by Minikube was accessed using curl.

![Application Response](screenshots/q9-app-response.png)

The NodePort service allows the application to be accessed from outside the Kubernetes cluster.

### 4. Scale the Deployment and Replace a Pod

```bash
kubectl scale deployment hello-app --replicas=4 -n capstone
kubectl rollout status deployment/hello-app -n capstone
kubectl get pods -n capstone
```

![Four Replicas](screenshots/q9-four-replicas.png)

The deployment was scaled from two replicas to four replicas.

```bash
kubectl delete pod hello-app-6fd846b9b4-4vhxt -n capstone
kubectl rollout status deployment/hello-app -n capstone
kubectl get pods -n capstone
```

![Pod Replacement](screenshots/q9-pod-replacement.png)

After deleting the pod hello-app-6fd846b9b4-4vhxt, Kubernetes automatically created a replacement pod to maintain the required number of four replicas. This is Kubernetes self-healing.

### 5. Rolling Update and Rollback

The default greeting in `app.py` was changed to "Hello from Kubernetes" to create a new application version.

```bash
docker build -t hello-app:v3 .
minikube image load hello-app:v3

kubectl set image deployment/hello-app hello-app=hello-app:v3 -n capstone
kubectl rollout status deployment/hello-app -n capstone
kubectl get pods -n capstone
kubectl rollout history deployment/hello-app -n capstone

kubectl get deployment hello-app -n capstone -o jsonpath='{.spec.template.spec.containers[0].image}'
echo
```

![Rolling Update](screenshots/q9-rolling-update.png)

Kubernetes gradually replaced the v2 pods with v3 pods during the rolling update.

```bash
kubectl rollout undo deployment/hello-app -n capstone
kubectl rollout status deployment/hello-app -n capstone
kubectl rollout history deployment/hello-app -n capstone

kubectl get deployment hello-app -n capstone -o jsonpath='{.spec.template.spec.containers[0].image}'
echo
```

![Rollback](screenshots/q9-rollback.png)

The deployment was successfully rolled back to hello-app:v2. Rollback helps restore the previous working version when a new update causes issues.

---
## Question 10: Kubernetes Volume

### 1. Create a PersistentVolumeClaim

A PersistentVolumeClaim named hello-pvc was created with a storage request of 1Gi and ReadWriteOnce access mode.

```bash
kubectl apply -f pvc.yaml
kubectl get pvc -n capstone
kubectl get pv
```

![PVC Creation](screenshots/q10-pvc-creation.png)

The PersistentVolumeClaim requests persistent storage for the application.

### 2. Scale the Deployment and Mount the Volume

```bash
kubectl scale deployment hello-app --replicas=1 -n capstone
docker run --rm --entrypoint id hello-app:v2
kubectl apply -f deployment-volume.yaml
kubectl rollout status deployment/hello-app -n capstone
kubectl get pods -n capstone
kubectl exec deployment/hello-app -n capstone -- ls -ld /data
kubectl exec deployment/hello-app -n capstone -- ls -l /data
```

![Volume Mount](screenshots/q10-volume-mount.png)

The deployment was scaled to one replica and the PersistentVolumeClaim was mounted at /data.

The fsGroup was configured using the application user's group ID to provide appropriate permissions for accessing the mounted storage.

### 3. Verify Data Persistence After Pod Deletion

```bash
minikube service hello-service -n capstone --url
```

The application was accessed using the URL returned by Minikube.

```bash
kubectl exec deployment/hello-app -n capstone -- cat /data/visits.txt
kubectl get pods -n capstone
```

![Before Pod Deletion](screenshots/q10-before-pod-deletion.png)

```bash
POD_NAME=$(kubectl get pods -n capstone -l app=hello-app -o jsonpath='{.items[0].metadata.name}')

kubectl delete pod "$POD_NAME" -n capstone
kubectl rollout status deployment/hello-app -n capstone
kubectl get pods -n capstone

kubectl exec deployment/hello-app -n capstone -- cat /data/visits.txt
kubectl get pvc -n capstone
kubectl get pv
```

![After Pod Deletion](screenshots/q10-after-pod-deletion.png)

After deleting the original pod, Kubernetes created a replacement pod. The visit count was retained because the new pod mounted the same persistent storage.

The readiness and liveness probes also increase the visit count whenever they access the application.

### 4. Create and Mount a ConfigMap

A ConfigMap named hello-config was created containing a text file named config.txt.

```bash
kubectl apply -f configmap.yaml
kubectl get configmap -n capstone
kubectl describe configmap hello-config -n capstone

kubectl apply -f deployment-volume.yaml
kubectl rollout status deployment/hello-app -n capstone

kubectl exec deployment/hello-app -n capstone -- ls -l /config
kubectl exec deployment/hello-app -n capstone -- cat /config/config.txt
```

The ConfigMap was mounted at /config as a read-only volume.

```bash
kubectl exec deployment/hello-app -n capstone -- sh -c 'echo "Modified" >> /config/config.txt'
```

![ConfigMap Verification](screenshots/q10-configmap.png)

The configuration file could be read inside the container, but the write attempt returned `Permission denied`. The `readOnly: true` setting in the deployment specifies that the ConfigMap is mounted read-only.

### 5. Difference Between emptyDir and PersistentVolumeClaim

emptyDir is temporary storage that exists during the lifetime of a pod. Its data is lost when the pod is deleted. It is useful for temporary files, caching and sharing data between containers.

A PersistentVolumeClaim provides persistent storage that exists independently of a pod. The data can be accessed by a replacement pod even after the original pod is deleted. It is useful for databases and applications that require persistent data.

---
## Question 11: Ansible Playbook

### 1. Create an Inventory File

An inventory file named `inventory.ini` was created to target localhost using a local connection.

```ini
[local]
localhost ansible_connection=local ansible_python_interpreter=/usr/bin/python3
```

```bash
ansible -i inventory.ini all -m ping
```

The ping command was used to verify that Ansible could communicate with the local machine.

### 2. Create the Deployment Playbook

A playbook named `deploy.yml` was created to automate the application deployment.

The playbook performs the following operations:

- Creates an application directory.
- Copies `app.py`, `requirements.txt` and Dockerfile.
- Builds the Docker image.
- Starts the application container on port 5002.

The community.docker collection was used to manage Docker images and containers through Ansible.

```bash
ansible-galaxy collection install community.docker
```

### 3. Configure Variables

The following variables were defined in the playbook:

```yaml
vars:
  app_dir: "{{ lookup('env', 'HOME') }}/hello-ansible-app"
  image_name: hello-app
  image_tag: ansible-v1
  app_port: 5002
  container_name: hello-ansible
```

Variables were used to make the playbook reusable and to avoid hardcoding values in multiple tasks.

### 4. Verify the Application with Retries

The uri module was used to check whether the application returned HTTP status code 200.

```yaml
- name: Verify application returns HTTP 200
  ansible.builtin.uri:
    url: "http://localhost:{{ app_port }}/"
    method: GET
    status_code: 200
    return_content: true
  register: app_response
  until: app_response.status | default(0) == 200
  retries: 5
  delay: 3
```

The task retries the HTTP request if the application is not immediately available.

### 5. Execute the Playbook Twice

The syntax of the playbook was validated before execution.

```bash
ansible-playbook -i inventory.ini deploy.yml --syntax-check
```

First execution:

```bash
ansible-playbook -i inventory.ini deploy.yml
```

![First Execution](screenshots/q11-first-run.png)

During the first execution, Ansible created the application directory, copied the required files, built the Docker image and started the container.

```bash
docker ps --filter name=hello-ansible
docker images hello-app
curl http://localhost:5002
ls -l ~/hello-ansible-app
```

![Application Response](screenshots/q11-app-response.png)

The application was successfully deployed and accessed through port 5002.

Second execution:

```bash
ansible-playbook -i inventory.ini deploy.yml
```

![Second Execution](screenshots/q11-second-run.png)

During the second execution, Ansible verified the existing configuration without making unnecessary changes. The play recap displayed `changed=0` and `failed=0`.

This is idempotency: running the same playbook again leaves the existing deployment unchanged.

---
## Question 12: Jenkins Simple Pipeline

### 1. Install Python Virtual Environment

```bash
sudo apt update
sudo apt install -y python3-venv python3-pip curl git
sudo systemctl status jenkins --no-pager
```

![Jenkins Setup](screenshots/q12-jenkins-setup.png)

The required Python packages were installed on the Jenkins server to create virtual environments and install application dependencies.

### 2. Create an Application Test

A `test_app.py` file was created using pytest to test the application's home route.

The test uses a temporary `DATA_DIR` to avoid modifying the actual application data.

The test verifies the HTTP status code, greeting, visit count and the stored visits.txt file.

### 3. Create a Declarative Jenkins Pipeline

A Jenkinsfile was created with five stages:

- Checkout
- Setup
- Test
- Deploy
- Verify

The pipeline automates source code retrieval, dependency installation, testing, deployment and application verification.

### 4. Configure the Setup Stage

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt pytest
```

A Python virtual environment was created to isolate the application dependencies.

The application requirements and pytest were installed inside the virtual environment.

The Test stage executes the automated test before deploying the application.

### 5. Configure the Deploy Stage

The application was deployed directly on the Jenkins server without using Docker containers.

The deployment directory was configured as:

/var/lib/jenkins/hello-app

The `DATA_DIR` was configured as:

/var/lib/jenkins/hello-app/data

The previous application process was stopped using its stored process ID.

The updated application was started in the background using Flask on port 5001.

`JENKINS_NODE_COOKIE=dontKillMe` was configured to prevent Jenkins from terminating the application after the build completed.

### 6. Verify and Archive Build Artifacts

```bash
curl http://localhost:5001
```

The application was verified using curl.

A `version.txt` file was created containing the Jenkins build number.

The application files, test file, Jenkinsfile and `version.txt` were archived as build artifacts.

![Build Artifacts](screenshots/q12-build-artifacts.png)

### 7. Create and Execute the Jenkins Pipeline Job

A Pipeline job named DevOps-Capstone-Pipeline was created using Pipeline script from SCM.

Repository:
https://github.com/Kabil-081/Devops-Capstone.git

Branch: main

Script Path: Jenkinsfile

The pipeline was executed successfully with all five stages completed.

![Pipeline Stage View](screenshots/q12-stage-view.png)

![Console Output-1](screenshots/q12-console-output-1.png)
![Console Output-2](screenshots/q12-console-output-2.png)
![Console Output-3](screenshots/q12-console-output-3.png)
![Console Output-4](screenshots/q12-console-output-4.png)
```bash
curl http://localhost:5001
```

![First Application Response](screenshots/q12-first-app-response.png)

The application continued running on port 5001 after the Jenkins build completed.

### 8. Update the Application and Execute Again

The default greeting in `app.py` was changed to "Hello from Jenkins".

```bash
git add app.py
git commit -m "DM-8: Update greeting for Jenkins redeployment"
git push origin main
```

The Jenkins pipeline was executed again to deploy the updated application.

![Second Build](screenshots/q12-second-build.png)

```bash
curl http://localhost:5001
```

![Updated Application Response](screenshots/q12-updated-app-response.png)

The updated greeting was displayed successfully.

Jenkins fetched the updated code, ran the test and deployed the new version from GitHub.

---
