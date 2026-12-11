# projeto-comp-2
# BetControl — Sistema de Controle e Conscientização sobre Apostas (v2.0)

## Título

**BetControl: Simulador de Impacto Financeiro das Apostas Online**

## Integrantes

* **Daniel de Jesus Dias** — RA: `22609661`
* **Luiz Henrique Correa** — RA: `22610001`

## Descrição

Sistema web desenvolvido em Python com Programação Orientada a Objetos (POO), Interface Gráfica Web (`Flask` + `HTML/CSS`) e Persistência de Dados (`JSON`). A aplicação permite ao usuário registrar suas apostas online (simples ou esportivas), acompanhar ganhos, perdas e saldo em tempo real entre diferentes sessões e visualizar, por meio de um simulador financeiro integrado, o impacto real das apostas no orçamento — comparando o dinheiro perdido com alternativas de investimento como Poupança e Tesouro Direto.

## Justificativa

O Brasil regulamentou as apostas esportivas online, o que impulsionou o crescimento exponencial das "bets". Estudos mostram que grande parte dos apostadores perde mais do que ganha, comprometendo sua renda mensal. Diante da necessidade de conscientização financeira, o BetControl oferece uma interface visual simples, moderna e acessível para que o apostador enxergue, de forma clara e objetiva, o quanto está perdendo — e quanto poderia acumular caso investisse esse dinheiro.

## Funcionalidades

* **Interface Gráfica Web Interativa:** Dashboard responsivo com cards de resumo financeiro em tempo real, formulários separados para apostas simples e esportivas e tabela de histórico.
* **Persistência de Dados Automática:** Todas as apostas registradas são serializadas e salvas automaticamente em arquivo local (`dados_betcontrol.json`), garantindo que os dados permaneçam armazenados mesmo após encerrar o servidor.
* **Registrar Apostas Simples:** Cadastro de apostas de qualquer categoria (cassino, roleta, corridas, etc.) com descrição, valor e resultado.
* **Registrar Apostas Esportivas:** Cadastro específico para partidas de futebol (time, adversário, valor e resultado).
* **Simulação de Investimentos:** Cálculo automático de quanto o valor total perdido renderia em 1 ano na Poupança ($6,2\%$ a.a.) e no Tesouro Direto ($12,7\%$ a.a.).

## Temas Abordados (POO)

| Conceito | Onde é aplicado |
| :--- | :--- |
| **Abstração e Separação de Responsabilidades** | Divisão modular entre regras de negócio (`Aposta`, `Usuario`), camada de persistência (`GerenciadorDados`) e interface web (`app.py` / `index.html`). |
| **Herança** | `ApostaEsportiva` herda atributos (`descricao`, `valor`, `ganhou`) e comportamentos base da classe mãe `Aposta`. |
| **Composição** | `Usuario` possui uma coleção (`list`) de objetos `Aposta`; `GerenciadorDados` manipula e reconstrói instâncias de `Usuario` e `Aposta`. |
| **Polimorfismo** | Os métodos `tipo_label()` e `to_dict()` são sobrescritos em `ApostaEsportiva` para fornecer formatação e serialização específicas. |

## Tecnologias e Bibliotecas

* **Linguagem:** Python 3.10+
* **Frontend:** HTML5 e CSS3 (Dark Mode responsivo)
* **Paradigma:** Programação Orientada a Objetos (POO)
* **Bibliotecas:**
  * `Flask` — microframework web responsável pela interface gráfica e rotas HTTP
  * `json` (nativa do Python) — serialização e persistência dos dados das apostas
  * `os` (nativa do Python) — verificação de existência do arquivo de armazenamento local

## Repositório

* **GitHub:** [https://github.com/danrevoltz/projeto-comp-2](https://github.com/danrevoltz/projeto-comp-2)

## Estrutura do Projeto

```text
projeto-comp-2/
├── templates/
│   └── index.html              → Interface gráfica web (Dashboard, formulários e histórico)
├── app.py                      → Servidor web Flask e rotas de controle
├── models.py                   → Classes de domínio (Aposta, ApostaEsportiva, Usuario) e Persistência (GerenciadorDados)
├── dados_betcontrol.json       → Arquivo gerado automaticamente para persistência das apostas
├── diagrama_de_classes_v2.png  → Diagrama de classes UML atualizado
└── README.md                   → Documentação e relatório do projeto
```

## Como Executar

1. Clone o repositório:
```bash
git clone https://github.com/danrevoltz/projeto-comp-2.git
cd projeto-comp-2
```

2. Instale a dependência do Flask:
```bash
pip install flask
```

3. Execute a aplicação:
```bash
python app.py
```

4. Acesse no navegador o endereço exibido no terminal:
```text
http://127.0.0.1:5000
```

## Distribuição das Tarefas

| Tarefa | Responsável |
| :--- | :--- |
| Classes de Domínio (`Aposta`, `ApostaEsportiva`, `Usuario`) | Daniel de Jesus Dias (`22609661`) |
| Persistência de Dados (`GerenciadorDados` / JSON) | Luiz Henrique Correa (`22610001`) |
| Interface Gráfica Web (`app.py` e `templates/index.html`) | Ambos |
| Diagrama de Classes Atualizado | Daniel de Jesus Dias (`22609661`) |
| Repositório, Relatório e Apresentação | Ambos |

## Roteiro de Apresentação (Defesa Oral)

1. **Problema real:** O impacto financeiro negativo das apostas online no orçamento dos brasileiros.
2. **Evolução da solução (v2.0):** Migração da interface de terminal para uma aplicação web com Flask e implementação de armazenamento persistente em JSON.
3. **Demonstração ao vivo (Persistência):** Cadastrar apostas pelo navegador, encerrar o servidor no terminal (`Ctrl+C`), iniciá-lo novamente e recarregar a página para comprovar que os dados continuam salvos.
4. **Arquitetura e POO:** Apresentar o diagrama de classes explicando herança, composição, polimorfismo (`to_dict` / `tipo_label`) e a separação entre modelos, persistência e interface.
5. **Conclusão:** Demonstrar no painel de simulação quanto o prejuízo acumulado renderia se fosse aplicado no Tesouro Direto.
