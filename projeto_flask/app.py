from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')
@app.route('/relatorios')
def relatorios():
    return render_template('relatorios.html')
@app.route('/user')
def user():
    return render_template('usuarios.html')
@app.route('/config')
def config():
    return render_template('config.html')

if __name__ == '__main__':
    app.run(debug=True)