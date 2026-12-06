from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class EventoAviso(db.Model):
    __tablename__ = "eventos_avisos"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(120), nullable=False)
    tipo = db.Column(db.String(30), nullable=False)  # ensaio, apresentacao, aviso
    data_hora = db.Column(db.String(30), nullable=True)
    local = db.Column(db.String(120), nullable=True)
    mensagem = db.Column(db.Text, nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class MaterialRepertorio(db.Model):
    __tablename__ = "materiais_repertorio"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(120), nullable=False)
    naipe_foco = db.Column(db.String(40), nullable=True)  # soprano, contralto, tenor, baixo, misto
    observacoes = db.Column(db.String(250), nullable=True)


class Integrante(db.Model):
    __tablename__ = "integrantes"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    naipe = db.Column(db.String(40), nullable=False)


class RegistroPresenca(db.Model):
    __tablename__ = "registros_presenca"

    id = db.Column(db.Integer, primary_key=True)
    integrante_id = db.Column(db.Integer, db.ForeignKey("integrantes.id"), nullable=False)
    evento_id = db.Column(db.Integer, db.ForeignKey("eventos_avisos.id"), nullable=False)
    presente = db.Column(db.Boolean, default=True, nullable=False)
