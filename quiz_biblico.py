import sys


def limpar_tela():
    print("\n" * 3)


def pausar():
    input("\nPressione ENTER para continuar...")


PERGUNTAS_CRIANCAS = [
    {
        "pergunta": "Quem construiu a grande arca para sobreviver ao Dilúvio?",
        "alternativas": {
            "A": "Moisés",
            "B": "Noé",
            "C": "Davi",
        },
        "correta": "B",
        "explicacao": "Noé obedeceu a Jeová e construiu a arca. (Gênesis 6–8)",
    },
    {
        "pergunta": "Quem era o menino que ouviu Jeová chamá-lo durante a noite?",
        "alternativas": {
            "A": "Samuel",
            "B": "Salomão",
            "C": "Jacó",
        },
        "correta": "A",
        "explicacao": "Samuel ouviu a voz de Jeová quando ainda era menino. (1 Samuel 3:1-10)",
    },
    {
        "pergunta": "Qual é o primeiro livro da Bíblia?",
        "alternativas": {
            "A": "Êxodo",
            "B": "Gênesis",
            "C": "Salmos",
        },
        "correta": "B",
        "explicacao": "Gênesis é o primeiro livro da Bíblia e fala sobre o início de tudo.",
    },
    {
        "pergunta": "Quem nasceu em um estábulo em Belém e foi colocado em uma manjedoura?",
        "alternativas": {
            "A": "Moisés",
            "B": "João Batista",
            "C": "Jesus",
        },
        "correta": "C",
        "explicacao": "Jesus nasceu em Belém e foi colocado em uma manjedoura. (Lucas 2:4-7)",
    },
    {
        "pergunta": "Quem derrotou o gigante Golias com uma funda e uma pedra?",
        "alternativas": {
            "A": "Saul",
            "B": "Davi",
            "C": "Sansão",
        },
        "correta": "B",
        "explicacao": "Davi confiou em Jeová e derrotou Golias. (1 Samuel 17)",
    },
    {
        "pergunta": "Quem foi lançado na cova dos leões por continuar orando a Jeová?",
        "alternativas": {
            "A": "Daniel",
            "B": "José",
            "C": "Jonas",
        },
        "correta": "A",
        "explicacao": "Daniel continuou orando a Jeová e foi protegido na cova dos leões. (Daniel 6)",
    },
    {
        "pergunta": "Qual profeta foi engolido por um grande peixe?",
        "alternativas": {
            "A": "Isaías",
            "B": "Elias",
            "C": "Jonas",
        },
        "correta": "C",
        "explicacao": "Jonas foi engolido por um grande peixe e sobreviveu. (Jonas 1:17)",
    },
    {
        "pergunta": "Quantos dias e noites Jesus jejuou no deserto antes de ser tentado pelo Diabo?",
        "alternativas": {
            "A": "10",
            "B": "40",
            "C": "3",
        },
        "correta": "B",
        "explicacao": "Jesus jejuou 40 dias e 40 noites. (Mateus 4:1, 2)",
    },
    {
        "pergunta": "Quem subiu em uma árvore para ver Jesus passar?",
        "alternativas": {
            "A": "Zaqueu",
            "B": "Pedro",
            "C": "Paulo",
        },
        "correta": "A",
        "explicacao": "Zaqueu subiu em uma figueira para ver Jesus. (Lucas 19:1-4)",
    },
    {
        "pergunta": "Que homem muito forte recebeu força especial de Jeová, mas a perdeu ao ser desobediente?",
        "alternativas": {
            "A": "Elias",
            "B": "Sansão",
            "C": "Gideão",
        },
        "correta": "B",
        "explicacao": "Sansão recebeu grande força de Jeová, mas a perdeu quando desobedeceu. (Juízes 16)",
    },
    {
        "pergunta": "Quem criou os céus, a Terra e tudo o que existe?",
        "alternativas": {
            "A": "Jeová Deus",
            "B": "Os humanos",
            "C": "O acaso",
        },
        "correta": "A",
        "explicacao": "Jeová é o Criador de todas as coisas. (Gênesis 1:1; Jeremias 10:12)",
    },
    {
        "pergunta": "O que é um anjo, segundo a Bíblia?",
        "alternativas": {
            "A": "Um animal que mora na floresta",
            "B": "Uma pessoa espiritual que mora no céu e serve a Jeová",
            "C": "Uma estrela no céu",
        },
        "correta": "B",
        "explicacao": "Anjos são pessoas espirituais que Jeová criou para ajudá-lo. (Salmo 103:20)",
    },
    {
        "pergunta": "Jeová preparou a Terra para ser o lar de quem?",
        "alternativas": {
            "A": "Somente dos anjos",
            "B": "Dos humanos e dos animais",
            "C": "De robôs",
        },
        "correta": "B",
        "explicacao": "Jeová fez a Terra como um lindo lar para os humanos e os animais. (Isaías 45:18)",
    },
    {
        "pergunta": "Quem foi o primeiro homem que Jeová criou?",
        "alternativas": {
            "A": "Abraão",
            "B": "Moisés",
            "C": "Adão",
        },
        "correta": "C",
        "explicacao": "Adão foi o primeiro homem criado por Jeová. (Gênesis 1:26, 27; 2:7)",
    },
    {
        "pergunta": "Jeová criou muitos tipos de animais. Qual destas opções é verdadeira?",
        "alternativas": {
            "A": "Jeová só criou animais que voam",
            "B": "Jeová criou animais que andam, voam, nadam e rastejam",
            "C": "Jeová não criou os animais",
        },
        "correta": "B",
        "explicacao": "Jeová fez uma grande variedade de animais. (Gênesis 1:20-25)",
    },
]


PERGUNTAS_ADULTOS = [
    {
        "pergunta": "Em qual livro da Bíblia encontramos o relato detalhado da criação em seis dias e do sétimo dia de descanso?",
        "alternativas": {
            "A": "Êxodo",
            "B": "Gênesis",
            "C": "Salmos",
        },
        "correta": "B",
        "explicacao": "O relato da criação se encontra em Gênesis capítulos 1 e 2.",
        "nivel": 1,
    },
    {
        "pergunta": "Quem foi usado por Jeová para conduzir os israelitas na saída do Egito?",
        "alternativas": {
            "A": "Abraão",
            "B": "Moisés",
            "C": "Josué",
        },
        "correta": "B",
        "explicacao": "Moisés foi usado por Jeová para libertar Israel do Egito. (Êxodo 3:10)",
        "nivel": 1,
    },
    {
        "pergunta": "Qual livro bíblico contém muitos cânticos e orações poéticas a Jeová?",
        "alternativas": {
            "A": "Provérbios",
            "B": "Isaías",
            "C": "Salmos",
        },
        "correta": "C",
        "explicacao": "O livro de Salmos contém cânticos e orações inspiradas.",
        "nivel": 1,
    },
    {
        "pergunta": "Quem escreveu a maioria das cartas (epístolas) cristãs gregas?",
        "alternativas": {
            "A": "Pedro",
            "B": "Paulo",
            "C": "Tiago",
        },
        "correta": "B",
        "explicacao": "O apóstolo Paulo escreveu grande parte das cartas cristãs. (2 Pedro 3:15, 16)",
        "nivel": 1,
    },
    {
        "pergunta": "Qual rei de Israel é conhecido por ter pedido sabedoria a Jeová em vez de riquezas?",
        "alternativas": {
            "A": "Saul",
            "B": "Salomão",
            "C": "Ezequias",
        },
        "correta": "B",
        "explicacao": "Salomão pediu sabedoria para julgar o povo. (1 Reis 3:9-12)",
        "nivel": 2,
    },
    {
        "pergunta": "Qual apóstolo negou Jesus três vezes antes de o galo cantar?",
        "alternativas": {
            "A": "João",
            "B": "Pedro",
            "C": "Tiago",
        },
        "correta": "B",
        "explicacao": "Pedro negou Jesus três vezes, mas depois se arrependeu profundamente. (Mateus 26:69-75)",
        "nivel": 2,
    },
    {
        "pergunta": "Em qual livro encontramos uma visão detalhada dos eventos do fim deste sistema de coisas?",
        "alternativas": {
            "A": "Revelação (Apocalipse)",
            "B": "Daniel",
            "C": "Jeremias",
        },
        "correta": "A",
        "explicacao": "O livro de Revelação (Apocalipse) contém muitas visões proféticas sobre o futuro.",
        "nivel": 2,
    },
    {
        "pergunta": "Quem foi o apóstolo conhecido como 'filho do trovão' junto com seu irmão?",
        "alternativas": {
            "A": "João",
            "B": "André",
            "C": "Filipe",
        },
        "correta": "A",
        "explicacao": "Tiago e João foram chamados de 'filhos do trovão'. (Marcos 3:17)",
        "nivel": 2,
    },
    {
        "pergunta": "Qual profeta teve a visão de um vale cheio de ossos secos que voltaram à vida?",
        "alternativas": {
            "A": "Ezequiel",
            "B": "Isaías",
            "C": "Jeremias",
        },
        "correta": "A",
        "explicacao": "Ezequiel teve a visão do vale de ossos secos. (Ezequiel 37:1-10)",
        "nivel": 3,
    },
    {
        "pergunta": "Em qual capítulo da Bíblia encontramos a expressão 'novo céu e nova terra'?",
        "alternativas": {
            "A": "Isaías 65",
            "B": "Salmo 37",
            "C": "Mateus 24",
        },
        "correta": "A",
        "explicacao": "Jeová promete 'novos céus e nova terra' em Isaías 65:17.",
        "nivel": 3,
    },
    {
        "pergunta": "Qual profeta interpretou o sonho de Nabucodonosor sobre uma grande imagem feita de diferentes metais?",
        "alternativas": {
            "A": "Jeremias",
            "B": "Daniel",
            "C": "Ezequiel",
        },
        "correta": "B",
        "explicacao": "Daniel interpretou o sonho da grande imagem, mostrando a sucessão de potências mundiais. (Daniel 2)",
        "nivel": 3,
    },
    {
        "pergunta": "Em qual carta encontramos a descrição detalhada do amor cristão, muitas vezes lida em casamentos?",
        "alternativas": {
            "A": "Romanos 12",
            "B": "1 Coríntios 13",
            "C": "Gálatas 5",
        },
        "correta": "B",
        "explicacao": "1 Coríntios 13 descreve as qualidades do amor cristão.",
        "nivel": 3,
    },
    {
        "pergunta": "Qual salmo fala de forma poética sobre Jeová como nosso Pastor, que nos conduz a pastos verdejantes?",
        "alternativas": {
            "A": "Salmo 1",
            "B": "Salmo 23",
            "C": "Salmo 91",
        },
        "correta": "B",
        "explicacao": "O Salmo 23 descreve Jeová como o Pastor amoroso que cuida de suas ovelhas.",
        "nivel": 1,
    },
    {
        "pergunta": "Segundo Tiago 1:13, quem não tenta a ninguém com o mal?",
        "alternativas": {
            "A": "Jeová Deus",
            "B": "Jesus Cristo",
            "C": "O Diabo",
        },
        "correta": "A",
        "explicacao": "Tiago 1:13 mostra que Jeová não tenta a ninguém com o mal.",
        "nivel": 2,
    },
    {
        "pergunta": "Qual livro bíblico destaca a importância da sabedoria prática para a vida diária, com muitos provérbios curtos?",
        "alternativas": {
            "A": "Provérbios",
            "B": "Eclesiastes",
            "C": "Jó",
        },
        "correta": "A",
        "explicacao": "O livro de Provérbios traz conselhos práticos para a vida diária.",
        "nivel": 1,
    },
]


PISTAS_PERSONAGENS = [
    {
        "resposta": "Noé",
        "tipo": "personagem",
        "nivel": 1,
        "pistas": [
            "Fui avisado por Jeová sobre algo que as pessoas achavam impossível de acontecer.",
            "Construí algo enorme que levou muitos anos para ficar pronto.",
            "Sobrevivi a um grande Dilúvio junto com minha família e muitos animais.",
        ],
        "referencias": "Gênesis capítulos 6 a 9",
    },
    {
        "resposta": "Davi",
        "tipo": "personagem",
        "nivel": 1,
        "pistas": [
            "Eu era o mais novo de vários irmãos e cuidava de ovelhas.",
            "Enfrentei um guerreiro gigante confiando em Jeová.",
            "Mais tarde me tornei rei de Israel.",
        ],
        "referencias": "1 Samuel 16 e 17; 2 Samuel 7",
    },
    {
        "resposta": "Daniel",
        "tipo": "personagem",
        "nivel": 1,
        "pistas": [
            "Fui levado cativo para uma terra estrangeira quando ainda era jovem.",
            "Continuei orando a Jeová mesmo quando isso foi proibido.",
            "Passei uma noite em um lugar cheio de feras, mas saí ileso.",
        ],
        "referencias": "Daniel capítulos 1 e 6",
    },
    {
        "resposta": "Jonas",
        "tipo": "personagem",
        "nivel": 1,
        "pistas": [
            "Recebi uma missão, mas inicialmente tentei fugir dela.",
            "Pasei três dias em um lugar nada confortável.",
            "Depois de ser salvo, cumpri minha tarefa em uma grande cidade.",
        ],
        "referencias": "Livro de Jonas capítulos 1 a 4",
    },
    {
        "resposta": "Moisés",
        "tipo": "personagem",
        "nivel": 1,
        "pistas": [
            "Quando bebê, fui colocado em um cesto sobre as águas para ser salvo.",
            "Passei muitos anos como pastor antes de receber uma grande missão.",
            "Conduzi um povo inteiro para fora da escravidão no Egito.",
        ],
        "referencias": "Êxodo capítulos 1 a 4; 12 a 14",
    },
    {
        "resposta": "Jesus",
        "tipo": "personagem",
        "nivel": 1,
        "pistas": [
            "Meu nascimento foi anunciado por anjos.",
            "Eu pregava sobre o Reino de Deus e fazia muitos milagres.",
            "Entreguei minha vida para que pessoas de todas as nações pudessem ser salvas.",
        ],
        "referencias": "Mateus 1 e 4; João 3:16; Lucas 4:43",
    },
    {
        "resposta": "Abraão",
        "tipo": "personagem",
        "nivel": 2,
        "pistas": [
            "Saí da minha terra sem saber exatamente para onde iria, confiando em Jeová.",
            "Fui chamado de amigo de Deus.",
            "Jeová prometeu que por meio da minha descendência todas as nações seriam abençoadas.",
        ],
        "referencias": "Gênesis capítulos 12, 15, 17 e 22",
    },
    {
        "resposta": "Ester",
        "tipo": "personagem",
        "nivel": 2,
        "pistas": [
            "Fui escolhida para ser rainha em um reino estrangeiro.",
            "Meu tio me incentivou a falar a favor do meu povo.",
            "Arrisquei a vida ao entrar diante do rei sem ser chamada.",
        ],
        "referencias": "Livro de Ester capítulos 1 a 8",
    },
    {
        "resposta": "José",
        "tipo": "personagem",
        "nivel": 2,
        "pistas": [
            "Tive sonhos que mostravam coisas sobre o futuro.",
            "Fui vendido pelos meus próprios irmãos.",
            "Me tornei responsável por guardar alimento no Egito e salvei muitas pessoas da fome.",
        ],
        "referencias": "Gênesis capítulos 37, 39 a 41",
    },
    {
        "resposta": "Elias",
        "tipo": "personagem",
        "nivel": 2,
        "pistas": [
            "Enfrentei profetas de uma falsa religião no monte Carmelo.",
            "Jeová respondeu com fogo do céu.",
            "Fui levado para longe em um carro de fogo.",
        ],
        "referencias": "1 Reis 17 e 18; 2 Reis 2:1-12",
    },
    {
        "resposta": "Rute",
        "tipo": "personagem",
        "nivel": 2,
        "pistas": [
            "Deixei meu povo para ficar com minha sogra.",
            "Disse: 'O seu povo será o meu povo, e o seu Deus será o meu Deus.'",
            "Colhia espigas atrás dos ceifeiros e mostrei lealdade.",
        ],
        "referencias": "Livro de Rute capítulos 1 a 4",
    },
    {
        "resposta": "Salmo 23",
        "tipo": "passagem",
        "nivel": 1,
        "pistas": [
            "Fala sobre um Pastor que guia e protege suas ovelhas.",
            "Menciona pastos verdejantes e águas de descanso.",
            "É um dos cânticos mais conhecidos, começando com 'Jeová é o meu Pastor'.",
        ],
        "referencias": "Salmo 23:1-6",
    },
    {
        "resposta": "João 3:16",
        "tipo": "passagem",
        "nivel": 1,
        "pistas": [
            "Mostra o grande amor de Deus pela humanidade.",
            "Fala de um Filho unigênito enviado para que todo aquele que exerce fé tenha vida eterna.",
            "É um dos versículos mais citados quando se fala do amor de Deus.",
        ],
        "referencias": "João 3:16",
    },
    {
        "resposta": "Isaías 11",
        "tipo": "passagem",
        "nivel": 2,
        "pistas": [
            "Descreve um tempo em que animais como o lobo e o cordeiro viverão em paz.",
            "Mostra uma criança guiando animais que hoje seriam perigosos.",
            "Fala de um renovo que sairá do toco de Jessé, trazendo justiça.",
        ],
        "referencias": "Isaías 11:1-10",
    },
    {
        "resposta": "Revelação 21:3, 4",
        "tipo": "passagem",
        "nivel": 3,
        "pistas": [
            "Promete que Deus enxugará toda lágrima dos olhos.",
            "Diz que não haverá mais morte, nem lamento, nem dor.",
            "Fala de coisas anteriores que terão passado.",
        ],
        "referencias": "Revelação (Apocalipse) 21:3, 4",
    },
    {
        "resposta": "Daniel 2",
        "tipo": "passagem",
        "nivel": 3,
        "pistas": [
            "Relata um sonho sobre uma grande imagem feita de vários metais.",
            "Mostra uma pedra que atinge a imagem e se torna um grande monte.",
            "Ajuda a entender a sucessão de potências mundiais e o Reino de Deus.",
        ],
        "referencias": "Daniel capítulo 2",
    },
]


def fazer_perguntas(lista_perguntas):
    pontos = 0
    for i, q in enumerate(lista_perguntas, start=1):
        limpar_tela()
        nivel = q.get("nivel")
        if nivel is not None:
            print(f"Level {nivel} - Pergunta {i}/{len(lista_perguntas)}")
        else:
            print(f"Pergunta {i}/{len(lista_perguntas)}")
        print("-" * 40)
        print(q["pergunta"])
        print()
        for letra, texto in q["alternativas"].items():
            print(f"{letra}) {texto}")

        resposta = input("\nSua resposta (A, B ou C): ").strip().upper()
        while resposta not in q["alternativas"].keys():
            resposta = input("Opção inválida. Digite A, B ou C: ").strip().upper()

        correta = q["correta"]
        if resposta == correta:
            print("\nCorreto! Muito bem.")
            pontos += 1
        else:
            print("\nNão foi a melhor escolha desta vez.")

        print(f"Resposta correta: {correta}) {q['alternativas'][correta]}")

        print("Explicação:")
        print(q["explicacao"])

        pausar()

    return pontos


def jogar_criancas():
    limpar_tela()
    print("=== MODO CRIANÇAS ===")
    print("Quiz de curiosidades bíblicas para crianças: começa fácil e vai ficando mais difícil.")
    pausar()

    pontos = fazer_perguntas(PERGUNTAS_CRIANCAS)

    limpar_tela()
    print("=== RESULTADO - CRIANÇAS ===")
    print(f"Você acertou {pontos} de {len(PERGUNTAS_CRIANCAS)} perguntas.")

    if pontos == len(PERGUNTAS_CRIANCAS):
        print("Excelente! Você mostrou que está aprendendo bem os princípios bíblicos.")
    elif pontos >= len(PERGUNTAS_CRIANCAS) // 2:
        print("Muito bem! Continue estudando e aprendendo mais sobre Jeová.")
    else:
        print("Não desanime. Com estudo e oração, você pode melhorar cada vez mais.")

    pausar()


def jogar_adultos():
    limpar_tela()
    print("=== MODO ADULTOS ===")
    print("Quiz de conhecimento bíblico para adultos em níveis: complete um nível para desbloquear o próximo.")
    pausar()

    # Níveis disponíveis nas perguntas de adultos
    niveis_disponiveis = sorted({q.get("nivel", 1) for q in PERGUNTAS_ADULTOS})

    total_pontos = 0
    total_perguntas = 0
    completou_todos_niveis = True

    for nivel in niveis_disponiveis:
        perguntas_nivel = [q for q in PERGUNTAS_ADULTOS if q.get("nivel", 1) == nivel]
        if not perguntas_nivel:
            continue

        limpar_tela()
        print(f"=== LEVEL {nivel} ===")
        print("Para avançar para o próximo nível, é preciso ter um bom aproveitamento neste.")
        pausar()

        pontos_nivel = fazer_perguntas(perguntas_nivel)
        total_pontos += pontos_nivel
        total_perguntas += len(perguntas_nivel)

        limpar_tela()
        print(f"=== RESULTADO - LEVEL {nivel} ===")
        print(f"Você acertou {pontos_nivel} de {len(perguntas_nivel)} perguntas neste nível.")

        # Regra de aprovação: pelo menos metade, arredondando para cima
        minimo_para_passar = (len(perguntas_nivel) + 1) // 2
        if pontos_nivel >= minimo_para_passar:
            print("Parabéns! Você passou para o próximo nível.")
            pausar()
        else:
            print("Você ainda não desbloqueou o próximo nível.")
            print("Use isso como motivação para revisar os textos bíblicos e tentar novamente.")
            completou_todos_niveis = False
            pausar()
            break

    limpar_tela()
    print("=== RESULTADO GERAL - MODO ADULTOS ===")
    print(f"Você acertou {total_pontos} de {total_perguntas} perguntas jogadas.")

    if completou_todos_niveis and total_perguntas > 0:
        if total_pontos == total_perguntas:
            print("Excelente! Você completou todos os níveis com aproveitamento máximo.")
        elif total_pontos >= total_perguntas // 2:
            print("Muito bom! Você concluiu todos os níveis. Continue aprofundando seu conhecimento bíblico.")
        else:
            print("Você concluiu todos os níveis, mas sempre há espaço para revisar e fortalecer o entendimento.")
    else:
        print("Você não concluiu todos os níveis desta vez. Que tal tentar novamente depois de revisar os textos?")

    pausar()


def menu_principal():
    while True:
        limpar_tela()
        print("====================================")
        print("  QUIZ BÍBLICO – FAÇA BOAS ESCOLHAS  ")
        print("====================================")
        print("Selecione o modo de jogo:")
        print("1) Modo Crianças")
        print("2) Modo Adultos")
        print("3) Sair")

        opcao = input("\nEscolha uma opção (1, 2 ou 3): ").strip()

        if opcao == "1":
            jogar_criancas()
        elif opcao == "2":
            jogar_adultos()
        elif opcao == "3":
            limpar_tela()
            print("Obrigado por jogar! Continue se aproximando de Jeová.")
            print("Encerrando...")
            break
        else:
            print("Opção inválida. Tente novamente.")
            pausar()


if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\n\nSaindo do jogo. Até logo!")
        sys.exit(0)
