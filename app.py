# When Flask starts, it begins here.

# Responsibilities:

# Start server
# Register routes 
# Connect frontend and backend



from flask import Flask

app = Flask(__name__)

@app.route("/")

def home():
    return "Hello, Pathfinder!"

if  __name__ == "__main__":
    app.run(debug=True)