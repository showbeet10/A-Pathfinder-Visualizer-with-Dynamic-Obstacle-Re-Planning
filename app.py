# When Flask starts, it begins here.

# Responsibilities:

# Start server
# Register routes 
# Connect frontend and backend

from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")

def home():
    # return "Hello, Pathfinder!"
    return render_template("index.html")     
         
#TILL HERE PYTHON READS DECORATOR----> PYTHON CREATES FUNCTION LIKE HERE HOME()--->DECORATOR RECIEVES FUNCTION ---> FLASK STORES MAPPING "/" ---->HOME()

if  __name__ == "__main__":
    app.run(debug=True)        
    
    
    



# Browser
# ↓
# HTTP GET Request
# ↓
# Flask Development Server
# ↓
# Routing System
# ↓
# Looks for "/"
# ↓
# Finds home()
# ↓
# Calls home()
# ↓
# Function executes
# ↓
# Returns "Hello, Pathfinder!"
# ↓
# Flask creates HTTP Response
# ↓
# Browser receives response
# ↓
# Browser displays
# Hello, Pathfinder!              