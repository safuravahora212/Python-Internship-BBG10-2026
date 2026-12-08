from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to the homepage!"

@app.route("/about")
def about():
    return "Welcome to About Page! This is Day 15 Routing."

@app.route("/contact")
def contact():
    return "Contact us at support@example.com"

@app.route("/help")
def help_page():
    return "This is the help page. How can we support you?"

@app.route("/square/<int:number>")
def square(number):
    result = number * number
    return f"The square of {number} is {result}"

if __name__ == "__main__":
    app.run(debug=True)