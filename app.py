from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    user = request.form['nm']
    return render_template('success.html', name=user)

if __name__ == '__main__':
    app.run(debug=True)
