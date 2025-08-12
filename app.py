from flask import Flask, render_template, request, redirect
from pymongo import MongoClient

app = Flask(__name__)

# Connect to MongoDB
client = MongoClient("mongodb+srv://aswinkumar13:Aswinkumar2007@cluster0.hk97nmc.mongodb.net/")
db = client["workshop_db"]
registrations = db["registrations"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        registrations.insert_one({"name": name, "email": email, "attended": False})
        return redirect("/")
    return render_template("register.html")

@app.route("/attendance")
def attendance():
    data = list(registrations.find())
    return render_template("attendance.html", registrations=data)

@app.route("/mark/<email>")
def mark_attendance(email):
    registrations.update_one({"email": email}, {"$set": {"attended": True}})
    return redirect("/attendance")

if __name__ == "__main__":
    app.run(debug=True)
