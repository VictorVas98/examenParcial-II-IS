from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "<h1>EXAMEN PARCIAL II INGENIERIA DE SOFTWARE</h1><p>Victor Abel Vásquez Morales</p>"

if __name__ == '__main__':
    app.run()