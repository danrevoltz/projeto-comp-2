from flask import Flask, redirect, render_template, request, url_for
from models import Aposta, ApostaEsportiva, GerenciadorDados

app = Flask(__name__)
db = GerenciadorDados()


@app.route("/")
def index():
    usuario = db.carregar()
    return render_template(
        "index.html",
        usuario=usuario,
        ganho=usuario.total_ganho(),
        perdido=usuario.total_perdido(),
        saldo=usuario.saldo(),
    )


@app.route("/adicionar_simples", methods=["POST"])
def adicionar_simples():
    usuario = db.carregar()
    descricao = request.form.get("descricao", "").strip()
    valor = float(request.form.get("valor", 0))
    ganhou = request.form.get("ganhou") == "on"

    if descricao and valor > 0:
        usuario.adicionar_aposta(Aposta(descricao, valor, ganhou))
        db.salvar(usuario)

    return redirect(url_for("index"))


@app.route("/adicionar_esportiva", methods=["POST"])
def adicionar_esportiva():
    usuario = db.carregar()
    time = request.form.get("time", "").strip()
    adversario = request.form.get("adversario", "").strip()
    valor = float(request.form.get("valor", 0))
    ganhou = request.form.get("ganhou") == "on"

    if time and adversario and valor > 0:
        usuario.adicionar_aposta(
            ApostaEsportiva(time, adversario, valor, ganhou)
        )
        db.salvar(usuario)

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)