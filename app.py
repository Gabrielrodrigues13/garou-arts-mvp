from flask import Flask, render_template


def create_app(test_config=None):
    """Cria uma instância da aplicação com configuração isolada."""
    app = Flask(__name__)
    if test_config is not None:
        app.config.update(test_config)

    @app.get('/')
    def index():
        """Exibe a página inicial de desenvolvimento."""
        return render_template('index.html')

    return app
