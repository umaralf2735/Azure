from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Halo! Aplikasi Flask PaaS Azure Student berjalan 🚀"

if __name__ == "__main__":
    app.run()
