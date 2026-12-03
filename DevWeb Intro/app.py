
import os
import logging

from datetime import datetime
from logging.handlers import RotatingFileHandler

from dotenv import load_dotenv
from flask import Flask, render_template, redirect, url_for, flash
from sqlalchemy.exc import SQLAlchemyError

from models import db, Candidato, Reserva, Prato
from form import CandidaturaForm, ReservaForm


# Carrega configurações locais
load_dotenv()

app = Flask(__name__)

# Configurações da aplicação
app.config['SECRET_KEY'] = os.environ.get(
    'SECRET_KEY',
    'chave-temporaria-apenas-desenvolvimento'
)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///restaurante.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Conecta com o DB
db.init_app(app)


# Log

os.makedirs('logs', exist_ok=True)

arquivo_log = RotatingFileHandler(
    'logs/app.log',
    maxBytes=1000000,
    backupCount=3,
    encoding='utf-8'
)

arquivo_log.setLevel(logging.INFO)
arquivo_log.setFormatter(
    logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s'
    )
)

app.logger.addHandler(arquivo_log)
app.logger.setLevel(logging.INFO)


# Tabela

with app.app_context():
    db.create_all()
    app.logger.info('Banco de dados inicializado.')


# Início

@app.route('/')
def inicio():
    return render_template('index.html')


# Menu

@app.route('/cardapio')
def cardapio():
    pratos = Prato.query.order_by(Prato.id).all()

    return render_template(
        'menu.html',
        pratos=pratos
    )


# Sobre nós

@app.route('/sobre')
def sobre():
    return render_template('sobrenos.html')


# Reserva

@app.route('/reservas', methods=['GET', 'POST'])
def reservas():

    form = ReservaForm()

    if form.validate_on_submit():

        try:
            horario = datetime.strptime(
                form.horario.data, '%H:%M'
            ).time()

            reserva = Reserva(
                nome=form.nome.data.strip(),
                email=form.email.data.strip().lower(),
                telefone=form.telefone.data.strip(),
                data=form.data.data,
                horario=horario,
                pessoas=int(form.pessoas.data),
                observacoes=form.observacoes.data
            )

            db.session.add(reserva)
            db.session.commit()

            app.logger.info(
                'Reserva cadastrada com ID %s',
                reserva.id
            )

            flash(
                'Sua solicitação de reserva foi registrada com sucesso!',
                'success'
            )

            return redirect(url_for('reservas'))

        except (SQLAlchemyError, ValueError):
            db.session.rollback()

            app.logger.exception(
                'Erro ao cadastrar reserva.'
            )

            flash(
                'Não foi possível registrar sua reserva. Tente novamente mais tarde.',
                'danger'
            )

    elif form.is_submitted():
        app.logger.warning(
            'Formulário de reserva recebido com dados inválidos.'
        )

    return render_template(
        'formreservas.html',
        form=form
    )


# Trabalhe conosco

@app.route('/trabalhe-conosco', methods=['GET', 'POST'])
def trabalhe_conosco():

    form = CandidaturaForm()

    if form.validate_on_submit():

        try:
            candidato = Candidato(
                nome=form.nome.data.strip(),
                email=form.email.data.strip().lower(),
                telefone=form.telefone.data.strip(),
                vaga=form.vaga.data,
                experiencia=form.experiencia.data,
                mensagem=form.mensagem.data
            )

            db.session.add(candidato)
            db.session.commit()

            app.logger.info(
                'Candidatura registrada com ID %s',
                candidato.id
            )

            flash(
                'Candidatura enviada com sucesso! Agradecemos seu interesse.',
                'success'
            )

            return redirect(url_for('trabalhe_conosco'))

        except SQLAlchemyError:
            db.session.rollback()

            app.logger.exception(
                'Erro ao cadastrar candidatura.'
            )

            flash(
                'Não foi possível registrar sua candidatura. Tente novamente.',
                'danger'
            )

    elif form.is_submitted():
        app.logger.warning(
            'Formulário de candidatura recebido com dados inválidos.'
        )

    return render_template(
        'trabalheconosco.html',
        form=form
    )


# Local

if __name__ == '__main__':
    app.run(debug=True)
