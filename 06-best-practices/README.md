# Module 06: Best Practices 🛡️

Making it work is step 1. Making it fast and secure is step 2.

## 📉 Optimizing Image Size

### Multi-Stage Builds
Imagine you write a Go or C++ app. You need the compiler to *build* it, but you don't need the compiler to *run* it.
Old way: One giant image with code + compiler.
New way:
1.  **Stage 1**: Build the app.
2.  **Stage 2**: Copy only the binary to a tiny Alpine image. Discard Stage 1.

See `src/Dockerfile.optimized` for an example.

## .dockerignore
Just like `.gitignore`. Don't copy `node_modules` or `.git` folder into your container! It slows down builds and wastes space.

## 🔒 Security

**Don't run as root!**
By default, Docker runs as root inside the container. If a hacker breaks out, they are root on your machine.
Always create a user.

```dockerfile
RUN adduser -D myuser
USER myuser
```

## 🧪 Lab: The Bloatware Challenge

1.  Build the "bad" image:
    ```bash
    docker build -f Dockerfile.bad -t huge-app .
    ```
2.  Check size:
    ```bash
    docker images huge-app
    ```
3.  Build the "good" image:
    ```bash
    docker build -f Dockerfile.good -t tiny-app .
    ```
4.  Compare!

## ✅ Knowledge Check

1.  **What is the purpose of `.dockerignore`?**
    <details>
    <summary>Click to reveal</summary>
    To prevent files from being sent to the Docker daemon, speeding up builds and reducing image size.
    </details>

2.  **Why should you use Multi-Stage builds?**
    <details>
    <summary>Click to reveal</summary>
    To separate build tools from runtime artifacts, resulting in much smaller production images.
    </details>

---
[Next Module: Capstone Project](../07-capstone-challenge)
