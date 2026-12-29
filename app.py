from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to my Python Application!"

@app.route('/about')
def about():
    return "This is my sample Flask application."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)