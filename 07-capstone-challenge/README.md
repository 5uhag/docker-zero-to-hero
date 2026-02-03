# Module 07: The Capstone Challenge 🏆

Congratulations on making it this far. Now, the training wheels are off.

## 🚩 The Mission

You have joined a new team. Their "legacy" application is a simple Node.js web server that uses Redis to store page views.
However, **it is broken**. The developer left these files:

-   `server.js` (The app code - DO NOT TOUCH THIS)
-   `Dockerfile` (Incomplete/Broken)
-   `docker-compose.yml` (Missing configurations)

## 🎯 Your Goals

1.  **Fix the Dockerfile**: It fails to build. It's missing dependencies? Wrong base image?
2.  **Fix the Compose file**: The app cannot connect to Redis.
3.  **Get it running**: `docker-compose up` should work, and visiting `localhost:3000` should show "Hello! View count: 1".

## 🔎 Hints

-   Check the `package.json` to see how to start the app.
-   Look at `server.js` to see what environment variables or hostnames it expects for Redis.
-   Remember Module 04 (Networking) and Module 05 (Compose).

Good luck!

---
[Click here for the Solution](../solution)
