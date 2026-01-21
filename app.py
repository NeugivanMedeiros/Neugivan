from flask import Flask
from database import database
from controllers.rotas import tarefa_bp

app = Flask( __name__)

app.register_blueprint(tarefa_bp)

if __name__== ' main ':
    database.init_database()

    print('SERVIDOR RODANDO NA PORTA 5000!')
    app.run(debug=True)