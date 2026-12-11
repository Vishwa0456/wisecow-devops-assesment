# Wisecow – Kubernetes Deployment with CI/CD and TLS

## 1. Project Overview

Wisecow is a simple web application that displays random cow wisdom using `fortune` and `cowsay`.

This project demonstrates containerization, Kubernetes deployment, automated CI/CD using GitHub Actions, and secure HTTPS communication using TLS.

## 2. Technologies Used

- **Application:** Bash Shell Script
- **Containerization:** Docker
- **Container Registry:** Docker Hub
- **Orchestration:** Kubernetes (Docker Desktop)
- **CI/CD:** GitHub Actions
- **Ingress Controller:** NGINX Ingress Controller
- **Security:** TLS, OpenSSL, Kubernetes Secrets
- **Version Control:** Git and GitHub

## 3. Project Structure

```text
wisecow/
├── .github/
│   └── workflows/
│       └── deploy.yml
├── k8s/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
├── Dockerfile
├── wisecow.sh
├── README.md
└── LICENSE
```

## 4. Application Setup

### Prerequisites

- Docker
- Kubernetes-enabled Docker Desktop
- kubectl
- Git
- OpenSSL

### Run the application locally

Install the required packages on Ubuntu:

```bash
sudo apt update
sudo apt install fortune-mod fortunes-min cowsay netcat-openbsd -y
```

Make the script executable and run it:

```bash
chmod +x wisecow.sh
./wisecow.sh
```

The application listens on port `4499`.

## 5. Docker Containerization

A Dockerfile was created to package the Wisecow application and its dependencies into a Docker image.

### Build the Docker image

```bash
docker build -t vishwanath57/wisecow:1.0 .
```

### Run the container

```bash
docker run -d \
  --name wisecow-container \
  -p 4499:4499 \
  vishwanath57/wisecow:1.0
```

### Verify the container

```bash
docker ps
```

Access the application:

```text
http://localhost:4499
```

## 6. Kubernetes Deployment

Kubernetes manifests were created to deploy and expose the Wisecow application.

### Deployment

The `k8s/deployment.yaml` manifest defines the application Deployment, container image, replica count, and container port.

Apply the Deployment:

```bash
kubectl apply -f k8s/deployment.yaml
```

### Service

The `k8s/service.yaml` manifest exposes the application through a NodePort Service.

Apply the Service:

```bash
kubectl apply -f k8s/service.yaml
```

### Verify Kubernetes resources

```bash
kubectl get deployments
kubectl get pods -o wide
kubectl get services
```

Application port: `4499`

NodePort: `30449`

## 7. CI/CD Using GitHub Actions

A GitHub Actions workflow was configured in:

```text
.github/workflows/deploy.yml
```

The workflow automates the following steps whenever code is pushed to the `main` branch:

1. Checks out the repository.
2. Authenticates with Docker Hub.
3. Builds the Docker image.
4. Tags the image using the Git commit SHA and `latest`.
5. Pushes the images to Docker Hub.
6. Updates the Kubernetes Deployment manifest with the new image tag.
7. Applies Kubernetes manifests.
8. Waits for the Deployment rollout to complete.
9. Verifies the Kubernetes resources.

### GitHub Actions Secrets

The following repository secrets are configured:

| Secret | Purpose |
|---|---|
| `DOCKERHUB_USERNAME` | Docker Hub username |
| `DOCKERHUB_TOKEN` | Docker Hub access token |

The workflow uses a self-hosted GitHub Actions runner connected to the local Docker Desktop Kubernetes environment.

## 8. TLS Configuration and HTTPS

TLS was configured to enable secure communication with the Wisecow application through the NGINX Ingress Controller.

### Step 1: Generate a self-signed TLS certificate

```bash
mkdir -p /tmp/wisecow-tls
cd /tmp/wisecow-tls

openssl req -x509 -nodes -days 365 \
  -newkey rsa:2048 \
  -keyout tls.key \
  -out tls.crt \
  -subj "/CN=wisecow.local" \
  -addext "subjectAltName=DNS:wisecow.local"
```

### Step 2: Create a Kubernetes TLS Secret

```bash
kubectl create secret tls wisecow-tls \
  --cert=tls.crt \
  --key=tls.key \
  --namespace=default
```

Verify the Secret:

```bash
kubectl get secret wisecow-tls
```

### Step 3: Configure Kubernetes Ingress

The `k8s/ingress.yaml` manifest configures:

- Ingress class: `nginx`
- Hostname: `wisecow.local`
- Backend Service: `wisecow-service`
- Backend port: `4499`
- TLS Secret: `wisecow-tls`

Apply the Ingress:

```bash
kubectl apply -f k8s/ingress.yaml
```

### Step 4: Access the application over HTTPS

Add the following entry to the Windows hosts file:

```text
127.0.0.1 wisecow.local
```

Start port forwarding:

```bash
kubectl port-forward \
  -n nginx-ingress \
  service/nginx-ingress 8443:443
```

Open the application:

```text
https://wisecow.local:8443
```

**Note:** The certificate is self-signed, so the browser may display a security warning until the certificate is trusted. The port-forward command must remain running while accessing the application.

## 9. Deployment Verification

The following commands were used to verify the deployment:

```bash
kubectl get deployments
kubectl get pods -o wide
kubectl get services
kubectl get ingress
kubectl get secret wisecow-tls
kubectl get pods -n nginx-ingress
```

The deployment was verified successfully:

- Kubernetes Deployment: Ready
- Wisecow Pod: Running
- Kubernetes Service: Created
- NGINX Ingress Controller: Running
- Ingress: Configured for `wisecow.local`
- TLS Secret: Created successfully
- HTTPS application access: Verified

The GitHub Actions CI/CD workflow also completed successfully.

## 10. Docker Hub

Docker Hub repository:

https://hub.docker.com/r/vishwanath57/wisecow

## 11. GitHub Repository

Source code and deployment manifests:

https://github.com/Vishwa0456/wisecow-devops-assesment

## 12. Conclusion

The Wisecow application was successfully containerized using Docker and deployed to Kubernetes. A GitHub Actions CI/CD pipeline automates image building, publishing, and Kubernetes deployment. NGINX Ingress and TLS were configured to enable HTTPS communication with the application.

This project demonstrates practical implementation of containerization, Kubernetes orchestration, CI/CD automation, and secure application access.
