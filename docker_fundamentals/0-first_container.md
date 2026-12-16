
# Task 0 - Meet your first container

## Commands used

### Pull the image

```bash
docker pull nginx
docker images
```

### Run the container

```bash
docker run -d --name first-container -p 8080:80 nginx
```

Port 8080 was already in use, so I removed the failed
container and used port 8081 instead.

```bash
docker ps
docker rm first-container
docker run -d --name first-container -p 8081:80 nginx
docker ps
```

### Check the web server

```bash
curl http://localhost:8081
```

### Explore the container

```bash
docker exec -it first-container sh
pwd
cd /usr/share/nginx/html
ls
cat index.html
exit
```

### Read the logs

```bash
docker logs first-container
```

### Stop and remove the container

```bash
docker stop first-container
docker ps -a
docker rm first-container
docker ps -a
docker images
```

## Observations

1. I noticed that removing a container does not remove its image.
   The nginx image was still available after removing my container.

2. Port 8080 was already used by another container.
   Changing the host port to 8081 solved the problem.

3. When I entered the container, I found the index.html file
   that Nginx serves when I make a request with curl.
