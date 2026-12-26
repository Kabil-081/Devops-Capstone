import os
from flask import Flask

# Create the web application
app = Flask(__name__)

# Store the visit count in the data directory
DATA_FILE = os.path.join(os.getenv("DATA_DIR", "/data"), "visits.txt")


@app.route("/")
def hello():
    # Create the data folder if it does not exist
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

    # Read the previous visit count
    count = 0
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            count = int(f.read() or 0)

    # Increment and save the visit count
    count += 1
    with open(DATA_FILE, "w") as f:
        f.write(str(count))

    # Read the greeting from the environment variable
    greeting = os.getenv("GREETING", "Hello from Kubernetes")
    return f"{greeting}! Visits: {count}\n"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
