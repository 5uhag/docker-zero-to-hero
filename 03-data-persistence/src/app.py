import time
import os

DATA_DIR = "/app/data"
DATA_FILE = os.path.join(DATA_DIR, "todos.txt")

# Ensure directory exists
os.makedirs(DATA_DIR, exist_ok=True)

print(f"Starting Todo App... Saving data to {DATA_FILE}")

i = 1
while True:
    task = f"Task #{i}: Learn Docker Persistence\n"
    
    # Append to file
    with open(DATA_FILE, "a") as f:
        f.write(task)
    
    print(f"Added: {task.strip()}")
    
    # Read back to verify
    print("--- Current Todos ---")
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            print(f.read().strip())
    print("---------------------")
    
    i += 1
    time.sleep(5)
