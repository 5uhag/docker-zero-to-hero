# Module 01: Hello Docker 🐋

Time to get your hands dirty. We are going to run our first container.

## 🏃 Your First Container

Run the following command:

```bash
docker run hello-world
```

### What just happened?
1.  **Unable to find image...**: Docker looked for `hello-world` on your machine and didn't find it.
2.  **Pulling from library...**: It went to Docker Hub (the internet registry) and downloaded the image.
3.  **Hello from Docker!**: It ran the container, which printed the message and then **exited**.

## 🕵️ Inspecting Containers

Run this to see running containers:

```bash
docker ps
```

You won't see `hello-world`! Why? Because it finished its job and stopped.
To see **all** containers (including stopped ones), run:

```bash
docker ps -a
```

You should see it there with a status of `Exited`.

## 🖥️ Interactive Mode

Let's run something more useful, like an Ubuntu OS inside a container.

```bash
docker run -it ubuntu bash
```

-   `-i`: Interactive (keep STDIN open).
-   `-t`: Allocate a pseudo-TTY.
-   `ubuntu`: The image name.
-   `bash`: The command to run inside.

You are now **inside** the container! Try running `ls` or `cat /etc/os-release`.
Type `exit` to leave.

## 🧹 Cleanup

Containers take up space. Let's clean up.

Remove a specific container (find ID from `docker ps -a`):
```bash
docker rm <container_id>
```

**Pro Tip:** Remove all stopped containers at once:
```bash
docker container prune
```

## ✅ Knowledge Check

1.  **Which flag is required to run a container in interactive mode so you can type commands?**
    <details>
    <summary>Click to reveal</summary>
    `-it` (interactive + tty)
    </details>

2.  **Does `docker ps` show stopped containers by default?**
    <details>
    <summary>Click to reveal</summary>
    No, you need `docker ps -a`.
    </details>

---
[Next Module: Building Images](../02-building-images)
