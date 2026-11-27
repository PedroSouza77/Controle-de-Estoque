from sqlalchemy import func
from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models import Produto
from decimal import Decimal, InvalidOperation
from pathlib import Path
from flask import send_from_directory

FRONTEND_DIR = Path(__file__).resolve().parents[3] / "frontend"

rotas = Blueprint("rotas", __name__)

@rotas.route("/")
def inicio():
    return send_from_directory(FRONTEND_DIR, "index.html")


@rotas.route("/<path:arquivo>")
def arquivos_frontend(arquivo):
    return send_from_directory(FRONTEND_DIR, arquivo)


# Converte um produto para JSON
def produto_para_dict(produto):
    return {
        "id": produto.id,
        "nome": produto.nome,
        "descricao": produto.descricao,
        "quantidade": produto.quantidade,
        "preco": str(produto.preco)
    }



# LISTAR PRODUTOS
@rotas.route("/api/produtos", methods=["GET"])
def listar_produtos():
    produtos = Produto.query.order_by(Produto.id).all()

    return jsonify([
        produto_para_dict(produto) for produto in produtos
    ]), 200


# BUSCAR UM PRODUTO PELO ID
@rotas.route("/api/produtos/<int:id>", methods=["GET"])
def buscar_produto(id):
    produto = db.session.get(Produto, id)

    if produto is None:
        return jsonify({"erro": "Produto não encontrado"}), 404

    return jsonify(produto_para_dict(produto)), 200


# CADASTRAR UM PRODUTO
@rotas.route("/api/produtos", methods=["POST"])
def cadastrar_produto():
    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Envie os dados em formato JSON"}), 400

    nome = dados.get("nome")
    descricao = dados.get("descricao", "")
    quantidade = dados.get("quantidade", 0)
    preco = dados.get("preco")

    if not isinstance(nome, str) or not nome.strip():
        return jsonify({"erro": "O nome é obrigatório"}), 400

    if len(nome.strip()) > 100:
        return jsonify({"erro": "O nome deve ter no máximo 100 caracteres"}), 400
    
    nome = nome.strip()

    produto_existente = Produto.query.filter(
        func.lower(Produto.nome) == nome.lower()
    ).first()

    if produto_existente:
        return jsonify({
            "erro": "Já existe um produto cadastrado com esse nome"
        }), 409

    if descricao is not None and not isinstance(descricao, str):
        return jsonify({"erro": "Descrição inválida"}), 400

    if descricao and len(descricao) > 255:
        return jsonify({"erro": "A descrição deve ter no máximo 255 caracteres"}), 400

    if isinstance(quantidade, bool) or not isinstance(quantidade, int) or quantidade < 0:
        return jsonify({"erro": "A quantidade deve ser um número inteiro não negativo"}), 400

    try:
        preco = Decimal(str(preco))

        if not preco.is_finite() or preco < 0:
            raise InvalidOperation

    except (InvalidOperation, ValueError, TypeError):
        return jsonify({"erro": "Informe um preço válido e não negativo"}), 400

    if preco.as_tuple().exponent < -2 or preco >= Decimal("100000000"):
        return jsonify({"erro": "O preço deve ter no máximo 2 casas decimais e 8 dígitos inteiros"}), 400

    novo_produto = Produto(
        nome=nome.strip(),
        descricao=descricao,
        quantidade=quantidade,
        preco=preco
    )

    try:
        db.session.add(novo_produto)
        db.session.commit()

        return jsonify({
            "mensagem": "Produto cadastrado com sucesso!",
            "produto": produto_para_dict(novo_produto)
        }), 201

    except Exception:
        db.session.rollback()
        return jsonify({"erro": "Não foi possível cadastrar o produto"}), 500


# ATUALIZAR UM PRODUTO
@rotas.route("/api/produtos/<int:id>", methods=["PUT"])
def atualizar_produto(id):
    produto = db.session.get(Produto, id)

    if produto is None:
        return jsonify({"erro": "Produto não encontrado"}), 404

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Envie os dados em formato JSON"}), 400

    nome = dados.get("nome", produto.nome)
    descricao = dados.get("descricao", produto.descricao)
    quantidade = dados.get("quantidade", produto.quantidade)
    preco = dados.get("preco", produto.preco)

    if not isinstance(nome, str) or not nome.strip():
        return jsonify({"erro": "Nome inválido"}), 400

    if len(nome.strip()) > 100:
        return jsonify({"erro": "O nome deve ter no máximo 100 caracteres"}), 400
    
    nome = nome.strip()

    produto_existente = Produto.query.filter(
        func.lower(Produto.nome) == nome.lower(),
        Produto.id != id
    ).first()

    if produto_existente:
        return jsonify({
            "erro": "Já existe outro produto cadastrado com esse nome"
        }), 409

    if descricao is not None and not isinstance(descricao, str):
        return jsonify({"erro": "Descrição inválida"}), 400

    if descricao and len(descricao) > 255:
        return jsonify({"erro": "A descrição deve ter no máximo 255 caracteres"}), 400

    if isinstance(quantidade, bool) or not isinstance(quantidade, int) or quantidade < 0:
        return jsonify({"erro": "Quantidade inválida"}), 400

    try:
        preco = Decimal(str(preco))

        if not preco.is_finite() or preco < 0:
            raise InvalidOperation

    except (InvalidOperation, ValueError, TypeError):
        return jsonify({"erro": "Preço inválido"}), 400

    if preco.as_tuple().exponent < -2 or preco >= Decimal("100000000"):
        return jsonify({"erro": "O preço deve ter no máximo 2 casas decimais e 8 dígitos inteiros"}), 400

    produto.nome = nome.strip()
    produto.descricao = descricao
    produto.quantidade = quantidade
    produto.preco = preco

    try:
        db.session.commit()

        return jsonify({
            "mensagem": "Produto atualizado com sucesso!",
            "produto": produto_para_dict(produto)
        }), 200

    except Exception:
        db.session.rollback()
        return jsonify({"erro": "Não foi possível atualizar o produto"}), 500


# EXCLUIR UM PRODUTO
@rotas.route("/api/produtos/<int:id>", methods=["DELETE"])
def excluir_produto(id):
    produto = db.session.get(Produto, id)

    if produto is None:
        return jsonify({"erro": "Produto não encontrado"}), 404

    try:
        db.session.delete(produto)
        db.session.commit()

        return jsonify({
            "mensagem": "Produto excluído com sucesso!"
        }), 200

    except Exception:
        db.session.rollback()
        return jsonify({"erro": "Não foi possível excluir o produto"}), 500
