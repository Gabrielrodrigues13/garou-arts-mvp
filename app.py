from flask import Flask, render_template

app = Flask(__name__)


@app.get('/')
def index():
    """Exibe a página inicial de desenvolvimento."""
    return render_template('index.html')
