from flask import Flask, request, redirect, url_for
from flask import Markup
from quiz_biblico import PERGUNTAS_CRIANCAS, PERGUNTAS_ADULTOS, PISTAS_PERSONAGENS

app = Flask(__name__)


def obter_lista_perguntas(modo):
    if modo == "criancas":
        return PERGUNTAS_CRIANCAS
    if modo == "adultos":
        return PERGUNTAS_ADULTOS
    return None


@app.route("/")
def index():
    html = """
    <html>
    <head>
        <meta charset='utf-8'>
        <title>Quiz Bíblico – Faça Boas Escolhas</title>
        <style>
            body { font-family: Arial, sans-serif; background-color: #f4f4f4; margin: 0; padding: 0; }
            .container { max-width: 700px; margin: 40px auto; background: #fff; padding: 24px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }
            h1 { text-align: center; color: #333; }
            .btn { display: block; width: 100%; padding: 12px; margin: 10px 0; text-align: center; text-decoration: none; border-radius: 4px; font-weight: bold; }
            .btn-criancas { background-color: #4caf50; color: #fff; }
            .btn-adultos { background-color: #2196f3; color: #fff; }
            .btn-sair { background-color: #9e9e9e; color: #fff; }
            p { text-align: center; color: #555; }
        </style>
    </head>
    <body>
        <div class='container'>
            <h1>Quiz Bíblico</h1>
            <p>Escolha o modo de jogo para começar. As perguntas ficam mais difíceis com o tempo.</p>
            <a class='btn btn-criancas' href='""" + url_for('quiz', modo='criancas') + """'>Modo Crianças (Perguntas)</a>
            <a class='btn btn-adultos' href='""" + url_for('quiz', modo='adultos') + """'>Modo Adultos (Perguntas)</a>
            <a class='btn btn-adultos' href='""" + url_for('pistas') + """'>Jogo das Pistas (Detetive)</a>
        </div>
    </body>
    </html>
    """
    return html


@app.route("/quiz/<modo>", methods=["GET", "POST"])
def quiz(modo):
    perguntas = obter_lista_perguntas(modo)
    if perguntas is None:
        return "Modo inválido", 404

    try:
        indice = int(request.values.get("q", "0"))
    except ValueError:
        indice = 0

    try:
        pontos = int(request.values.get("pontos", "0"))
    except ValueError:
        pontos = 0

    # Feedback inicial vazio
    mensagem = ""
    mostrar_feedback = False
    letra_correta = ""
    texto_correto = ""
    explicacao = ""

    if request.method == "POST":
        resposta_usuario = request.form.get("resposta", "").upper().strip()
        if 0 <= indice < len(perguntas):
            pergunta_atual = perguntas[indice]
            letra_correta = pergunta_atual["correta"]
            texto_correto = pergunta_atual["alternativas"][letra_correta]
            explicacao = pergunta_atual.get("explicacao", "")
            if resposta_usuario == letra_correta:
                pontos += 1
                mensagem = "Correto! Muito bem."
            else:
                mensagem = "Não foi a melhor escolha desta vez."
            mostrar_feedback = True

        # Após mostrar feedback desta pergunta, o botão 'Próxima pergunta'
        # levará para a próxima, ou para o resultado se acabou.
        # Não avançamos 'indice' aqui; o link da próxima pergunta usará indice+1.

    if not (0 <= indice < len(perguntas)):
        return redirect(url_for("quiz", modo=modo, q=0, pontos=0))

    pergunta_atual = perguntas[indice]
    alternativas = pergunta_atual["alternativas"]

    # Se ainda não definimos letra_correta/texto_correto (primeiro GET), pegamos daqui
    if not letra_correta:
        letra_correta = pergunta_atual["correta"]
        texto_correto = pergunta_atual["alternativas"][letra_correta]
        explicacao = pergunta_atual.get("explicacao", "")

    proximo_indice = indice + 1
    acabou = proximo_indice >= len(perguntas)

    html = """
    <html>
    <head>
        <meta charset='utf-8'>
        <title>Quiz Bíblico</title>
        <style>
            body { font-family: Arial, sans-serif; background-color: #f4f4f4; margin: 0; padding: 0; }
            .container { max-width: 800px; margin: 40px auto; background: #fff; padding: 24px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); position: relative; }
            h1 { color: #333; }
            .badge { display: inline-block; padding: 4px 8px; border-radius: 4px; background: #eee; font-size: 12px; }
            .alternativa { margin: 8px 0; }
            button { padding: 10px 16px; margin-top: 12px; border: none; border-radius: 4px; background-color: #4caf50; color: #fff; font-size: 14px; cursor: pointer; }
            button:hover { background-color: #43a047; }
            .meta { color: #777; font-size: 13px; margin-bottom: 16px; }
            .feedback { margin-top: 16px; padding: 12px; border-radius: 4px; background-color: #f1f8e9; }
            .feedback-erro { background-color: #ffebee; }
            .btn-home { position: absolute; top: 8px; right: 12px; text-decoration: none; color: #555; text-align: center; font-size: 12px; }
            .btn-home-icon { display: block; font-size: 20px; line-height: 20px; }
            .btn-home-text { display: block; font-size: 11px; margin-top: 2px; }
            .btn-home:hover { color: #000; }
        </style>
    </head>
    <body>
        <div class='container'>
            <a class='btn-home' title='Voltar ao menu' href='""" + url_for("index") + """'>
                <span class='btn-home-icon'>⌂</span>
                <span class='btn-home-text'>Menu</span>
            </a>
            <div class='meta'>Modo: """ + ("Crianças" if modo == "criancas" else "Adultos") + """ | Pergunta """ + str(indice + 1) + """ de """ + str(len(perguntas)) + """ | Pontos atuais: """ + str(pontos) + """</div>
            <h1>""" + pergunta_atual["pergunta"] + """</h1>
    """

    if not mostrar_feedback:
        # Mostrar formulário de resposta
        html += """
            <form method='post'>
        """
        for letra, texto in alternativas.items():
            html += "<div class='alternativa'>"
            html += f"<label><input type='radio' name='resposta' value='{letra}' required> {letra}) {texto}</label>"
            html += "</div>"

        html += """
                <input type='hidden' name='q' value='""" + str(indice) + """'>
                <input type='hidden' name='pontos' value='""" + str(pontos) + """'>
                <button type='submit'>Responder</button>
            </form>
        """
    else:
        # Mostrar feedback com resposta correta e explicação
        classe_feedback = "feedback" if "Correto" in mensagem else "feedback feedback-erro"
        html += """
            <div class='""" + classe_feedback + """'>
                <p>""" + mensagem + """</p>
                <p><strong>Resposta correta:</strong> """ + letra_correta + ") """ + texto_correto + """</p>
        """
        if explicacao:
            html += """
                <p><strong>Explicação bíblica:</strong> """ + explicacao + """</p>
            """
        html += """
            </div>
        """

        if acabou:
            html += """
            <p style='margin-top: 16px;'>
                <a href='""" + url_for("resultado", modo=modo, pontos=pontos, total=len(perguntas)) + """'>Ver resultado final</a>
            </p>
            """
        else:
            html += """
            <p style='margin-top: 16px;'>
                <a href='""" + url_for("quiz", modo=modo, q=proximo_indice, pontos=pontos) + """'>Próxima pergunta</a>
            </p>
            """

    html += """
        </div>
    </body>
    </html>
    """

    return html


@app.route("/resultado/<modo>")
def resultado(modo):
    try:
        pontos = int(request.args.get("pontos", "0"))
    except ValueError:
        pontos = 0
    try:
        total = int(request.args.get("total", "0"))
    except ValueError:
        total = 0

    if modo == "criancas":
        titulo_modo = "Modo Crianças"
    elif modo == "adultos":
        titulo_modo = "Modo Adultos"
    else:
        titulo_modo = "Modo desconhecido"

    if total > 0:
        percentual = int((pontos / total) * 100)
    else:
        percentual = 0

    if pontos == total and total > 0:
        mensagem = "Excelente! Você mostrou bom conhecimento bíblico."
    elif pontos >= total // 2:
        mensagem = "Muito bem! Continue estudando a Bíblia."
    else:
        mensagem = "Boa tentativa. Continue estudando e você vai melhorar cada vez mais."

    html = """
    <html>
    <head>
        <meta charset='utf-8'>
        <title>Resultado do Quiz</title>
        <style>
            body { font-family: Arial, sans-serif; background-color: #f4f4f4; margin: 0; padding: 0; }
            .container { max-width: 700px; margin: 40px auto; background: #fff; padding: 24px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); text-align: center; position: relative; }
            h1 { color: #333; }
            p { color: #555; }
            .btn { display: inline-block; margin: 10px 6px; padding: 10px 16px; border-radius: 4px; text-decoration: none; font-weight: bold; }
            .btn-primary { background-color: #2196f3; color: #fff; }
            .btn-secondary { background-color: #9e9e9e; color: #fff; }
            .btn-home { position: absolute; top: 8px; right: 12px; text-decoration: none; color: #555; text-align: center; font-size: 12px; }
            .btn-home-icon { display: block; font-size: 20px; line-height: 20px; }
            .btn-home-text { display: block; font-size: 11px; margin-top: 2px; }
            .btn-home:hover { color: #000; }
        </style>
    </head>
    <body>
        <div class='container'>
            <a class='btn-home' title='Voltar ao menu' href='""" + url_for("index") + """'>
                <span class='btn-home-icon'>⌂</span>
                <span class='btn-home-text'>Menu</span>
            </a>
            <h1>""" + titulo_modo + """ - Resultado</h1>
            <p>Você acertou """ + str(pontos) + """ de """ + str(total) + """ perguntas (""" + str(percentual) + """%).</p>
            <p>""" + mensagem + """</p>
            <p>
                <a class='btn btn-primary' href='""" + url_for('quiz', modo=modo) + """'>Jogar novamente</a>
                <a class='btn btn-secondary' href='""" + url_for('index') + """'>Voltar ao início</a>
            </p>
        </div>
    </body>
    </html>
    """

    return html


@app.route("/pistas", methods=["GET", "POST"])
def pistas():
    personagens_todos = PISTAS_PERSONAGENS

    # Níveis de dificuldade disponíveis (1, 2, 3...)
    niveis_disponiveis = sorted({p.get("nivel", 1) for p in personagens_todos})

    try:
        nivel_dificuldade = int(request.values.get("nivel_dificuldade", str(min(niveis_disponiveis))))
    except ValueError:
        nivel_dificuldade = min(niveis_disponiveis)

    # Lista apenas dos casos deste nível de dificuldade
    personagens = [p for p in personagens_todos if p.get("nivel", 1) == nivel_dificuldade]
    personagens = personagens or personagens_todos

    try:
        indice = int(request.values.get("idx", "0"))
    except ValueError:
        indice = 0

    try:
        pistas_reveladas = int(request.values.get("pistas_reveladas", "1"))
    except ValueError:
        pistas_reveladas = 1

    try:
        pontos_totais = int(request.values.get("pontos", "0"))
    except ValueError:
        pontos_totais = 0

    try:
        acertos_nivel = int(request.values.get("acertos_nivel", "0"))
    except ValueError:
        acertos_nivel = 0

    if indice < 0 or indice >= len(personagens):
        indice = 0

    mensagem = ""

    if request.method == "POST":
        acao = request.form.get("acao", "")
        personagem_atual = personagens[indice]
        resposta_correta = personagem_atual["resposta"]

        if acao == "chutar":
            palpite = (request.form.get("palpite", "") or "").strip()
            if palpite and palpite.lower() == resposta_correta.lower():
                pontos_totais += 1
                acertos_nivel += 1
                mensagem = "Acertou! Era " + resposta_correta + "."
                indice += 1
                pistas_reveladas = 1
            else:
                mensagem = "Ainda não. Pense em mais uma pista."
                if pistas_reveladas < len(personagem_atual["pistas"]):
                    pistas_reveladas += 1
                else:
                    mensagem = "Resposta: " + resposta_correta + ". Vamos para o próximo."
                    indice += 1
                    pistas_reveladas = 1

        elif acao == "pular":
            indice += 1
            pistas_reveladas = 1

        # Verificações de fim do nível
        if indice >= len(personagens):
            total_nivel = len(personagens)
            minimo_para_passar = (total_nivel + 1) // 2

            if acertos_nivel >= minimo_para_passar:
                # Tenta avançar para o próximo nível de dificuldade
                pos_nivel = niveis_disponiveis.index(nivel_dificuldade)
                if pos_nivel + 1 < len(niveis_disponiveis):
                    proximo_nivel = niveis_disponiveis[pos_nivel + 1]
                    return redirect(url_for(
                        "pistas",
                        nivel_dificuldade=proximo_nivel,
                        idx=0,
                        pistas_reveladas=1,
                        pontos=pontos_totais,
                        acertos_nivel=0,
                    ))
                else:
                    # Concluiu todos os níveis
                    total_personagens = len(personagens_todos)
                    return redirect(url_for("resultado_pistas", pontos=pontos_totais, total=total_personagens))
            else:
                # Não passou para o próximo nível
                total_ate_agora = sum(len([p for p in personagens_todos if p.get("nivel", 1) == n])
                                       for n in niveis_disponiveis
                                       if n <= nivel_dificuldade)
                return redirect(url_for("resultado_pistas", pontos=pontos_totais, total=total_ate_agora))

    personagem_atual = personagens[indice]
    pistas_visiveis = personagem_atual["pistas"][:pistas_reveladas]

    html = """
    <html>
    <head>
        <meta charset='utf-8'>
        <title>Jogo das Pistas</title>
        <style>
            body { font-family: Arial, sans-serif; background-color: #f4f4f4; margin: 0; padding: 0; }
            .container { max-width: 800px; margin: 40px auto; background: #fff; padding: 24px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); position: relative; }
            h1 { color: #333; }
            .meta { color: #777; font-size: 13px; margin-bottom: 16px; }
            .pista { margin: 8px 0; padding-left: 8px; border-left: 3px solid #2196f3; }
            input[type='text'] { width: 100%; padding: 8px; margin-top: 8px; box-sizing: border-box; }
            button { padding: 10px 16px; margin-top: 12px; border: none; border-radius: 4px; background-color: #4caf50; color: #fff; font-size: 14px; cursor: pointer; }
            button:hover { background-color: #43a047; }
            .btn-secondary { background-color: #9e9e9e; margin-left: 8px; }
            .mensagem { margin-top: 10px; color: #555; }
            a { text-decoration: none; color: #2196f3; }
            .btn-home { position: absolute; top: 12px; right: 16px; text-decoration: none; font-size: 20px; color: #555; }
            .btn-home:hover { color: #000; }
        </style>
    </head>
    <body>
        <div class='container'>
            <a class='btn-home' title='Voltar ao menu' href='""" + url_for("index") + """'>⌂</a>
            <div class='meta'>Jogo das Pistas (Detetive) | Nível """ + str(nivel_dificuldade) + """ | Caso """ + str(indice + 1) + """ de """ + str(len(personagens)) + """ | Pontos: """ + str(pontos_totais) + """</div>
            <h1>Tente descobrir: pode ser um personagem ou uma passagem bíblica!</h1>
    """

    for i, pista in enumerate(pistas_visiveis, start=1):
        html += f"<div class='pista'><strong>Pista {i}:</strong> {pista}</div>"

    # Textos bíblicos para o jogador pesquisar sobre esse personagem
    refs = personagem_atual.get("referencias", "")
    if refs:
        html += "<p style='margin-top: 12px; font-size: 13px; color: #555;'><strong>Textos bíblicos para pesquisar:</strong> " + refs + "</p>"

    html += """
            <form method='post'>
                <input type='hidden' name='idx' value='""" + str(indice) + """'>
                <input type='hidden' name='nivel_dificuldade' value='""" + str(nivel_dificuldade) + """'>
                <input type='hidden' name='pistas_reveladas' value='""" + str(pistas_reveladas) + """'>
                <input type='hidden' name='pontos' value='""" + str(pontos_totais) + """'>
                <input type='hidden' name='acertos_nivel' value='""" + str(acertos_nivel) + """'>
                <label for='palpite'>Seu palpite (personagem ou passagem):</label>
                <input type='text' name='palpite' id='palpite' placeholder='Ex.: Noé, Davi, João 3:16 ...' required>
                <div>
                    <button type='submit' name='acao' value='chutar'>Chutar</button>
                    <button type='submit' name='acao' value='pular' class='btn-secondary'>Pular para o próximo</button>
                </div>
            </form>
    """

    if mensagem:
        html += "<div class='mensagem'>" + mensagem + "</div>"

    html += """
            <p style='margin-top: 16px;'><a href='""" + url_for("index") + """'>Voltar ao início</a></p>
        </div>
    </body>
    </html>
    """

    return html


@app.route("/resultado_pistas")
def resultado_pistas():
    try:
        pontos = int(request.args.get("pontos", "0"))
    except ValueError:
        pontos = 0
    try:
        total = int(request.args.get("total", "0"))
    except ValueError:
        total = 0

    if total > 0:
        percentual = int((pontos / total) * 100)
    else:
        percentual = 0

    if pontos == total and total > 0:
        mensagem = "Excelente! Você descobriu todos os personagens!"
    elif pontos >= total // 2:
        mensagem = "Muito bem! Você descobriu vários personagens."
    else:
        mensagem = "Boa tentativa. Continue estudando os relatos bíblicos e tente novamente."

    html = """
    <html>
    <head>
        <meta charset='utf-8'>
        <title>Resultado - Jogo das Pistas</title>
        <style>
            body { font-family: Arial, sans-serif; background-color: #f4f4f4; margin: 0; padding: 0; }
            .container { max-width: 700px; margin: 40px auto; background: #fff; padding: 24px; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); text-align: center; position: relative; }
            h1 { color: #333; }
            p { color: #555; }
            .btn { display: inline-block; margin: 10px 6px; padding: 10px 16px; border-radius: 4px; text-decoration: none; font-weight: bold; }
            .btn-primary { background-color: #2196f3; color: #fff; }
            .btn-secondary { background-color: #9e9e9e; color: #fff; }
            .btn-home { position: absolute; top: 8px; right: 12px; text-decoration: none; color: #555; text-align: center; font-size: 12px; }
            .btn-home-icon { display: block; font-size: 20px; line-height: 20px; }
            .btn-home-text { display: block; font-size: 11px; margin-top: 2px; }
            .btn-home:hover { color: #000; }
        </style>
    </head>
    <body>
        <div class='container'>
            <a class='btn-home' title='Voltar ao menu' href='""" + url_for("index") + """'>
                <span class='btn-home-icon'>⌂</span>
                <span class='btn-home-text'>Menu</span>
            </a>
            <h1>Jogo das Pistas - Resultado</h1>
            <p>Você descobriu """ + str(pontos) + """ de """ + str(total) + """ personagens (""" + str(percentual) + """%).</p>
            <p>""" + mensagem + """</p>
            <p>
                <a class='btn btn-primary' href='""" + url_for('pistas') + """'>Jogar novamente</a>
                <a class='btn btn-secondary' href='""" + url_for('index') + """'>Voltar ao início</a>
            </p>
        </div>
    </body>
    </html>
    """

    return html


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
