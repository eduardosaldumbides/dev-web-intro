
from decimal import Decimal

from app import app
from models import db, Prato

pratos = [
    ("Tábua de Queijos", "Seleção de queijos regionais com broa de milho.", "15.90", "entradas"),
    ("Sopa do Dia", "Legumes frescos com torradas temperadas.", "20.00", "entradas"),
    ("Bacalhau à Moda Tradicional", "Bacalhau com batatas a murro e legumes grelhados.", "68.00", "pratos"),
    ("Chuleta de Vitela Grelhada", "Vitela com batatas, arroz de brócolis e salada.", "80.00", "pratos"),
    ("Pudim", "Sobremesa cremosa tradicional.", "10.50", "sobremesas"),
    ("Mousse de Chocolate Caseira", "Chocolate 70% cacau com raspas de laranja.", "13.00", "sobremesas")
]

with app.app_context():
    for nome, descricao, preco, categoria in pratos:
        existente = Prato.query.filter_by(nome=nome).first()

        if not existente:
            prato = Prato(
                nome=nome,
                descricao=descricao,
                preco=Decimal(preco),
                categoria=categoria
            )
            db.session.add(prato)

    db.session.commit()
    print("Cardápio cadastrado com sucesso!")
