from flask import Flask
import threading

def server_2():
    app.run("127.0.0.1", 8080)

app = Flask(__name__)

@app.route("/")
def home_1():
    return "hallo von /"

@app.route("/login")
def home_login():
    return "hallo von login"

@app.route("/admin")
def home_admin():
    return "hallo von admin"



t = threading.Thread(target=server_2)
t.daemon = True
t.start()
app.run("127.0.0.1", 5000)