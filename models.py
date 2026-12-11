import json
import os


class Aposta:
    def __init__(self, descricao, valor, ganhou):
        self.descricao = descricao
        self.valor = float(valor)
        self.ganhou = bool(ganhou)

    def tipo_label(self):
        return "Simples"

    def to_dict(self):
        return {
            "tipo": "simples",
            "descricao": self.descricao,
            "valor": self.valor,
            "ganhou": self.ganhou,
        }


class ApostaEsportiva(Aposta):
    def __init__(self, time, adversario, valor, ganhou):
        descricao = f"{time} vs {adversario}"
        super().__init__(descricao, valor, ganhou)
        self.time = time
        self.adversario = adversario

    def tipo_label(self):
        return "Futebol"

    def to_dict(self):
        return {
            "tipo": "esportiva",
            "time": self.time,
            "adversario": self.adversario,
            "valor": self.valor,
            "ganhou": self.ganhou,
        }


class Usuario:
    def __init__(self, nome="Apostador"):
        self.nome = nome
        self.apostas = []

    def adicionar_aposta(self, aposta):
        self.apostas.append(aposta)

    def total_perdido(self):
        return sum(a.valor for a in self.apostas if not a.ganhou)

    def total_ganho(self):
        return sum(a.valor for a in self.apostas if a.ganhou)

    def saldo(self):
        return self.total_ganho() - self.total_perdido()


class GerenciadorDados:
    def __init__(self, arquivo="dados_betcontrol.json"):
        self.arquivo = arquivo

    def salvar(self, usuario):
        dados = {
            "nome": usuario.nome,
            "apostas": [a.to_dict() for a in usuario.apostas],
        }
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)

    def carregar(self):
        if not os.path.exists(self.arquivo):
            return Usuario("Usuário")

        with open(self.arquivo, "r", encoding="utf-8") as f:
            dados = json.load(f)

        usuario = Usuario(dados.get("nome", "Usuário"))
        for item in dados.get("apostas", []):
            if item["tipo"] == "esportiva":
                aposta = ApostaEsportiva(
                    item["time"], item["adversario"], item["valor"], item["ganhou"]
                )
            else:
                aposta = Aposta(
                    item["descricao"], item["valor"], item["ganhou"]
                )
            usuario.adicionar_aposta(aposta)
        return usuario