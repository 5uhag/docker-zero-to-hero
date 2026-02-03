# Module 03: Data Persistence 💾

By default, container data is **ephemeral**. When you delete the container, the data inside it is GONE unless you save it somewhere else.

## 🚫 The Problem

We have a simple "TODO" app in `src`. It saves tasks to a text file `data.txt`.

1.  Build the image:
    ```bash
    cd 03-data-persistence/src
    docker build -t todo-app .
    ```
2.  Run it:
    ```bash
    docker run -d --name my-todo todo-app
    ```
    *(Note: `-d` runs it in "detached" mode, in the background)*

3.  Wait a few seconds (the app writes a todo item every 5 seconds). Check logs:
    ```bash
    docker logs my-todo
    ```
4.  Kill the container:
    ```bash
    docker rm -f my-todo
    ```

**The data is lost.** If you run it again, it starts fresh.

## 💾 Solution 1: Volumes

Volumes are managed by Docker. They are the best way to persist data.

```bash
docker volume create todo-data
```

Now run the container and *mount* the volume to the folder where the app saves data (`/app/data`):

```bash
docker run -d --name my-persistent-todo -v todo-data:/app/data todo-app
```

Now if you delete `my-persistent-todo` and start a NEW one with the same volume `-v todo-data:/app/data`, your data will still be there!

## 🔗 Solution 2: Bind Mounts

Bind mounts link a folder on your **host machine** to the container. Great for development.

```bash
# Windows (PowerShell) - use ${PWD} for current directory
docker run -d -v ${PWD}/my-local-data:/app/data todo-app
```

Now check your local `my-local-data` folder. You'll see the file appear on your actual desktop!

## ✅ Knowledge Check

1.  **If I delete a container without a volume, what happens to the files created inside it?**
    <details>
    <summary>Click to reveal</summary>
    They are deleted permanently.
    </details>

2.  **Which type of mount is best for sharing source code between your host and the container during development?**
    <details>
    <summary>Click to reveal</summary>
    Bind Mounts.
    </details>

---
[Next Module: Networking](../04-networking)
