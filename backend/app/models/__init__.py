from app.extensions import db

class Produto(db.Model):
    __tablename__ = "produtos"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.String(255))
    quantidade = db.Column(db.Integer, nullable=False, default=0)
    preco = db.Column(db.Numeric(10, 2), nullable=False)