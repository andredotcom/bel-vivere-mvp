import os
from flask import Flask, render_template, request, redirect, url_for
from models import db, EventoAviso

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{os.path.join(BASE_DIR, 'bel_vivere.db')}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/", methods=["GET", "POST"])
def index():
    alerta = None
    tipo_alerta = None

    if request.method == "POST":
        titulo = (request.form.get("titulo") or "").strip()
        tipo = (request.form.get("tipo") or "").strip()
        data_hora = (request.form.get("data_hora") or "").strip()
        local = (request.form.get("local") or "").strip()
        mensagem = (request.form.get("mensagem") or "").strip()

        if not titulo or not tipo or not mensagem:
            alerta = "[!] Preencha titulo, tipo e mensagem antes de salvar."
            tipo_alerta = "erro"
        elif tipo in ("ensaio", "apresentacao") and not data_hora:
            alerta = "[!] Informe data e hora para ensaio ou apresentacao."
            tipo_alerta = "erro"
        else:
            novo_registro = EventoAviso(
                titulo=titulo,
                tipo=tipo,
                data_hora=data_hora or None,
                local=local or None,
                mensagem=mensagem,
            )
            db.session.add(novo_registro)
            db.session.commit()
            return redirect(url_for("index", status="ok"))

    if request.args.get("status") == "ok":
        alerta = "[OK] Registro salvo com sucesso."
        tipo_alerta = "sucesso"

    registros = EventoAviso.query.order_by(EventoAviso.id.desc()).all()
    return render_template("index.html", registros=registros, alerta=alerta, tipo_alerta=tipo_alerta)


if __name__ == "__main__":
    app.run(debug=True)
