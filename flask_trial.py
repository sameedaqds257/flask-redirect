from flask import Flask,redirect

app = Flask(__name__)

@app.route("/")
def hello_world():
    return redirect("http://crm6.kaiduweb.com:4306/index.php")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)