# Module 02: Building Images 🏗️

Running other people's images is fun, but now let's build our own.

## 📜 The Dockerfile

A `Dockerfile` is a recipe text file that tells Docker how to build your image.

### Key Instructions
-   `FROM`: The base image to start with (e.g., `python:3.9`, `node:14`). **Always the first line.**
-   `WORKDIR`: Sets the working directory inside the container.
-   `COPY`: Copies files from your computer (Host) to the container.
-   `RUN`: Runs commands *during the build process* (e.g., initializing dependencies).
-   `CMD`: The command that runs when the container *starts*.

## 🍳 Lab: Dockerizing a Python Script

We have a simple python script `app.py` in the `src` folder.

1.  Review the `src/app.py`. It just prints a message.
2.  Review the `src/Dockerfile`.
3.  **Build the image**:
    Navigate to the `src` directory in your terminal:
    ```bash
    cd 02-building-images/src
    ```
    Run the build command:
    ```bash
    docker build -t my-python-app .
    ```
    -   `-t my-python-app`: Tags (names) the image.
    -   `.`: The build context (current directory).

4.  **Run your new image**:
    ```bash
    docker run my-python-app
    ```

## 🍰 Layers

Every instruction in a Dockerfile creates a **layer**. Layers are cached. If you change line 5, Docker reuses layers 1-4. This makes builds super fast!

## ✅ Knowledge Check

1.  **Which instruction specifies the base image?**
    <details>
    <summary>Click to reveal</summary>
    `FROM`
    </details>

2.  **What is the difference between RUN and CMD?**
    <details>
    <summary>Click to reveal</summary>
    `RUN` executes during the *build* (installing things). `CMD` executes when the container *starts* (running the app).
    </details>

---
[Next Module: Data Persistence](../03-data-persistence)
