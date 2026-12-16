
# My First Docker Image

## Description

A simple Python Flask application running inside a Docker container.

## Build the image

```bash
docker build -t first-image .
```

## Run the container

```bash
docker run -d --name first-app -p 8081:5000 first-image
```

## Test the application

```bash
curl http://localhost:8081
```

Expected output: Hello from Docker!
