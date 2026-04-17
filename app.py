from flask import Flask

app = Flask(__name__)

#home route
@app.route("/")
def home():
    return "<p>Welcome to the Flask </p>"

#about route
@app.route("/about")
def about():
    return "<p>This is my first flask app</p>"

#contact route
@app.route("/contact")
def contact():
    return "<p>Contact us page</p>"