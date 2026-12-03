
from datetime import date

from flask_wtf import FlaskForm
from wtforms import (
    StringField, EmailField, TelField,
    DateField, SelectField, TextAreaField, SubmitField
)
from wtforms.validators import (
    DataRequired, Email, Length, Optional, ValidationError
)


# Formulário Trabalhe Conosco
class CandidaturaForm(FlaskForm):

    nome = StringField(
        'Nome completo',
        validators=[DataRequired(), Length(min=3, max=100)]
    )

    email = EmailField(
        'E-mail',
        validators=[DataRequired(), Email()]
    )

    telefone = TelField(
        'Telefone',
        validators=[DataRequired(), Length(min=10, max=20)]
    )

    vaga = SelectField(
        'Vaga desejada',
        choices=[
            ('', 'Selecione uma vaga'),
            ('Cozinheiro', 'Cozinheiro(a)'),
            ('Auxiliar de cozinha', 'Auxiliar de cozinha'),
            ('Garçom', 'Garçom/Garçonete'),
            ('Atendente', 'Atendente'),
            ('Recepcionista', 'Recepcionista'),
            ('Administrativo', 'Administrativo'),
            ('Financeiro', 'Financeiro'),
            ('Limpeza geral', 'Limpeza Geral')
        ],
        validators=[DataRequired()]
    )

    experiencia = TextAreaField(
        'Experiência anterior ou atual',
        validators=[Optional(), Length(max=2000)]
    )

    mensagem = TextAreaField(
        'Por que gostaria de trabalhar conosco?',
        validators=[Optional(), Length(max=2000)]
    )

    submit = SubmitField('Enviar candidatura')


# Formulário de Reserva
class ReservaForm(FlaskForm):

    nome = StringField(
        'Nome completo',
        validators=[DataRequired(), Length(min=3, max=100)]
    )

    email = EmailField(
        'E-mail',
        validators=[DataRequired(), Email()]
    )

    telefone = TelField(
        'Telefone',
        validators=[DataRequired(), Length(min=10, max=20)]
    )

    data = DateField(
        'Data da reserva',
        validators=[DataRequired()]
    )

    horario = SelectField(
        'Horário',
        choices=[
            ('', 'Selecione um horário'),
            ('12:00', '12:00'),
            ('13:00', '13:00'),
            ('14:00', '14:00'),
            ('18:00', '18:00'),
            ('19:00', '19:00'),
            ('20:00', '20:00'),
            ('21:00', '21:00')
        ],
        validators=[DataRequired()]
    )

    pessoas = SelectField(
        'Número de pessoas',
        choices=[
            ('', 'Selecione a quantidade'),
            ('1', '1 pessoa'),
            ('2', '2 pessoas'),
            ('3', '3 pessoas'),
            ('4', '4 pessoas'),
            ('5', '5 pessoas'),
            ('6', '6 ou mais pessoas')
        ],
        validators=[DataRequired()]
    )

    observacoes = TextAreaField(
        'Observações',
        validators=[Optional(), Length(max=2000)]
    )

    submit = SubmitField('Solicitar reserva')

    # Impede reservas em datas anteriores
    def validate_data(self, campo):
        if campo.data and campo.data < date.today():
            raise ValidationError(
                'A data da reserva não pode ser anterior à data atual.'
            )
