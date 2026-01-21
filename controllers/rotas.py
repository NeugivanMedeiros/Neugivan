from flask import Blueprint, request, jsonify
from tarefa import *

tarefa_bp = Blueprint('tarefas', __name__)

@tarefa_bp.route('/tarefas', methods=['POST'])
def criar_tarefa():
    dados = request.json

    nova_tarefa = Tarefa(titulo=dados['titulo'])

    nova_tarefa.save()

    return jsonify(nova_tarefa.to_dict()), 201
