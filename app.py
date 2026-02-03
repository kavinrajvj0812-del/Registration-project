
from flask import Flask, render_template, request
from pymongo import MongoClient
from werkzeug.security import generate_password_hash

app = Flask(__name__)

# Connect to local MongoDB
client = MongoClient("mongodb://localhost:27017/")  # default local MongoDB
db = client["registration_db"]
users_collection = db["users"]

# Route to render registration form
@app.route("/", methods=["GET"])
def index():
    return render_template("register.html")

# Route to handle form POST
@app.route("/register", methods=["POST"])
def do_register():
    username = request.form["username"]
    email = request.form["email"]
    password = generate_password_hash(request.form["password"])

    users_collection.insert_one({
        "username": username,
        "email": email,
        "password": password
    })

    return "User Registered Successfully!"

if __name__ == "__main__":
    app.run(debug=True)