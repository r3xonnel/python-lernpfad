from flask import Flask
import threading

app = Flask(__name__)

def starte_server(port):
    app.run(port=port)

@app.route("/login")
def login():
    return "hallo login"

@app.route("/admin")
def admin():
    return "hallo admin"

@app.route("/")
def pfad():
    return "hallo /"


t = threading.Thread(target=starte_server, args=(5000,))
t.daemon = True
t.start()
starte_server(8080)