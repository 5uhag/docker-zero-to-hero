# Module 04: Networking 🌐

Containers are lonely unless they talk to each other.

## 🕸️ The Docker Network

By default, containers can talk to the outside world, but they can't easily talk to *each other* by name unless they are on a custom network.

### The Lab: Web App + Database (Redis)

We want to connect a Python app to a Redis database.

1.  **Create a Network**:
    ```bash
    docker network create my-net
    ```

2.  **Start Redis** on that network:
    ```bash
    docker run -d --name my-redis --network my-net redis
    ```
    *Note: We named the container `my-redis`. This is important.*

3.  **Start the App** on the same network:
    ```bash
    # We use the 'redis' image just to test connection with 'redis-cli'
    docker run -it --network my-net redis sh
    ```

4.  **Test Connectivity**:
    Inside the container shell, try to ping the *name* of the other container:
    ```bash
    ping my-redis
    ```
    It works! Docker calculates the IP address for you using its internal DNS.

    You can also connect using redis-cli:
    ```bash
    redis-cli -h my-redis ping
    ```
    (Should reply `PONG`)

## 🌍 Port Mapping

To access a container from your **Host** (your browser), you need to map ports.

```bash
docker run -p 8080:80 nginx
```

-   `8080`: Port on your machine (localhost:8080).
-   `80`: Port inside the container.

## ✅ Knowledge Check

1.  **True or False: Containers on the default 'bridge' network can resolve each other by container name.**
    <details>
    <summary>Click to reveal</summary>
    False! You must create a custom network (`docker network create`) for DNS name resolution to work magically.
    </details>

2.  **If I run `docker run -p 3000:5000 my-app`, which port do I open in my browser?**
    <details>
    <summary>Click to reveal</summary>
    Port 3000.
    </details>

---
[Next Module: Docker Compose](../05-docker-compose)
