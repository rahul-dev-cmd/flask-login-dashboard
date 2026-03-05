from flask import Flask, render_template, request

app = Flask(__name__)

users = {
    "rahul": "2522",
    "amit": "@765ab",
    "priya": "abcd"
}

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    entered_username = request.form["username"].strip().lower()
    entered_password = request.form["password"].strip()

    if entered_username in users and users[entered_username] == entered_password:
        return render_template("success.html", user=entered_username)
    
    return "<h3>Invalid credentials</h3>"

if __name__ == "__main__":
    app.run(debug=True)