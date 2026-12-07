import unittest
from app import app, db, EventoAviso


class BelVivereTestCase(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
        self.client = app.test_client()
        with app.app_context():
            db.drop_all()
            db.create_all()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()

    def test_rota_inicial_retorna_200(self):
        resposta = self.client.get("/")
        self.assertEqual(resposta.status_code, 200)

    def test_criar_ensaio_valido(self):
        resposta = self.client.post(
            "/",
            data={
                "titulo": "Ensaio geral de Natal",
                "tipo": "ensaio",
                "data_hora": "09/12/2026 19:30",
                "local": "Salão Comunitário",
                "mensagem": "Trazer partitura revisada",
            },
            follow_redirects=True,
        )
        self.assertEqual(resposta.status_code, 200)
        with app.app_context():
            self.assertEqual(EventoAviso.query.count(), 1)

    def test_ensaio_sem_data_hora_exibe_alerta(self):
        resposta = self.client.post(
            "/",
            data={
                "titulo": "Ensaio sem horário",
                "tipo": "ensaio",
                "data_hora": "",
                "local": "Salão Comunitário",
                "mensagem": "Aviso de teste",
            },
            follow_redirects=True,
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertIn("Informe data e hora para ensaio ou apresentacao.", resposta.get_data(as_text=True))
        with app.app_context():
            self.assertEqual(EventoAviso.query.count(), 0)


if __name__ == "__main__":
    unittest.main()
