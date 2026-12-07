import os
import re
import sqlite3
from contextlib import closing
from flask import Flask, render_template, request, redirect, url_for


def create_app(test_config=None):
    """Cria uma instância da aplicação com configuração isolada."""
    app = Flask(__name__)
    app.config.from_mapping(DATABASE=os.path.join(app.instance_path, 'garou.sqlite3'))
    if test_config is not None:
        app.config.update(test_config)

    @app.get('/')
    def index():
        return render_template('index.html')

    @app.route('/clientes', methods=['GET', 'POST'])
    def clientes():
        os.makedirs(os.path.dirname(os.path.abspath(app.config['DATABASE'])), exist_ok=True)
        erro = None
        with closing(sqlite3.connect(app.config['DATABASE'])) as db:
            db.row_factory = sqlite3.Row
            db.execute('CREATE TABLE IF NOT EXISTS cliente (id_cliente INTEGER PRIMARY KEY, nome TEXT NOT NULL, email TEXT, telefone TEXT, data_cadastro TEXT DEFAULT CURRENT_DATE)')
            if request.method == 'POST':
                nome = request.form.get('nome', '').strip()
                email = request.form.get('email', '').strip()
                telefone = request.form.get('telefone', '').strip()
                if not nome or len(nome) > 120 or not (email or telefone) or len(email) > 254 or len(telefone) > 30 or (email and not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', email)) or (telefone and not re.fullmatch(r'[0-9()+ .-]{7,30}', telefone)):
                    erro = 'Informe um nome e pelo menos um contato válido.'
                else:
                    db.execute('INSERT INTO cliente (nome, email, telefone) VALUES (?, ?, ?)', (nome, email, telefone))
                    db.commit()
                    return redirect(url_for('clientes', salvo=1))
            q = request.args.get('q', '')[:120]
            rows = db.execute('SELECT * FROM cliente WHERE nome LIKE ? ORDER BY nome', ('%' + q + '%',)).fetchall()
        return render_template('clientes.html', clientes=rows, q=q, erro=erro, mensagem='Cliente cadastrado com sucesso!' if request.args.get('salvo') == '1' else None), 400 if erro else 200

    return app
