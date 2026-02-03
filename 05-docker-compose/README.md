# Module 05: Docker Compose 🐙

Running `docker run` commands manually is annoying. `docker network create` is easy to forget.
Enter **Docker Compose**.

## 🎼 The Maestro

Docker Compose allows you to define your **entire stack** (containers, networks, volumes) in a single YAML file called `docker-compose.yml`.

## 📝 The Lab: Python + Redis (Again, but easier)

Look at the `src` folder.

1.  **Review `docker-compose.yml`**:
    It defines two services: `app` and `redis`. It automatically creates a network for them.

2.  **Run it**:
    ```bash
    cd 05-docker-compose/src
    docker-compose up
    ```
    (Or `docker compose up` if you have the new plugin).

3.  **Scale it**:
    Want 3 copies of the python app?
    ```bash
    docker-compose up -d --scale app=3
    ```

4.  **Tear it down**:
    ```bash
    docker-compose down
    ```
    This removes containers AND the network. Clean!

## ✅ Knowledge Check

1.  **What is the command to start all services defined in your compose file in the background?**
    <details>
    <summary>Click to reveal</summary>
    `docker-compose up -d`
    </details>

2.  **Does Docker Compose create a default network for your services?**
    <details>
    <summary>Click to reveal</summary>
    Yes! You don't need to manually create one.
    </details>

---
[Next Module: Best Practices](../06-best-practices)
