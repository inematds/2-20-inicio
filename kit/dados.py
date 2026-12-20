"""Fonte única do kit 2-20-inicio.

Tudo o que é de Bill Gates vem da entrevista ao The Economist ("The full Bill Gates interview: the AI risks no
government is ready for", https://www.youtube.com/watch?v=AMhMZsPBm-g), conferido na transcrição local (Whisper large-v3), com o minuto.
O que é leitura do INEMA está marcado como leitura (campo "quem").
"""

FONTE = "Bill Gates ao The Economist (The Insider), dezembro de 2026"
FONTE_URL = "https://www.youtube.com/watch?v=AMhMZsPBm-g"

# A linha do turmoil: prazos que Gates deu, contados a partir da entrevista. São estimativas dele, não datas.
LINHA = [
    {
        "prazo": "já",
        "o_que": "Ataques digitais em nível nunca visto: agentes de IA dão a atacantes pouco sofisticados "
                 "a capacidade dos melhores. Bancos, hospitais, água e energia serão atacados com sucesso.",
        "fala": "we're going to see now a lot of cyber attacks. I mean at a level never seen in history",
        "min": "02:42",
        "quem": "Gates",
    },
    {
        "prazo": "2 anos",
        "o_que": "Grande impacto nos empregos de escritório (contabilidade, atendimento, processamento de "
                 "documentos). Programação já foi a primeira profissão alcançada.",
        "fala": "these things are now better than I was at my peak at writing code",
        "min": "17:30",
        "quem": "Gates",
    },
    {
        "prazo": "4 anos",
        "o_que": "Grande impacto no trabalho manual. Gates admite errar por um fator de dois: 4 anos para o "
                 "escritório e 6 para o manual, e mesmo assim \"um mundo ultra diferente\".",
        "fala": "let's say I'm wrong by a factor of two ... four years for white collar and six years for blue collar",
        "min": "18:20",
        "quem": "Gates",
    },
    {
        "prazo": "5 anos",
        "o_que": "Sem cooperação séria entre EUA, China e outros, a IA pode ser um saldo negativo para a "
                 "humanidade nesse período.",
        "fala": "would have to take place for this next five years not to have AI be a net negative",
        "min": "1:03:18",
        "quem": "Gates",
    },
    {
        "prazo": "5 a 6 anos",
        "o_que": "Troca do código escrito por pessoas por código escrito por IA, sem as falhas de segurança de "
                 "hoje. Até lá, o ataque leva vantagem sobre a defesa.",
        "fala": "it could take five or six years to do that complete replacement",
        "min": "03:48",
        "quem": "Gates",
    },
    {
        "prazo": "6 anos",
        "o_que": "Forte reação dos governos sobre o setor de IA, se não houver resposta para o emprego.",
        "fala": "If you look at a six-year timeframe, yes.",
        "min": "40:06",
        "quem": "Gates",
    },
    {
        "prazo": "menos de 20 anos",
        "o_que": "Um período de \"turbulência inacreditável\" (turmoil) antes de chegar ao mundo da abundância. "
                 "Ele admite que pode ser mais longo.",
        "fala": "I claim less than 20 years, but you can multiply to say it's longer. We have a period of unbelievable turmoil before we get to that world of abundance",
        "min": "21:51",
        "quem": "Gates",
    },
]

# A leitura do INEMA (do Nei), separada do que Gates disse.
LEITURA = (
    "Leitura do INEMA (Nei Maldaner), não de Gates: estamos entrando agora. Vêm uns 2 anos de muita agitação, "
    "quando o trabalho de tela muda primeiro, e depois uma transição longa, de até uns 20 anos, ao fim da qual "
    "as coisas podem estabilizar. Gates não promete que estabiliza: ele diz que o caso padrão é não gerirmos "
    "bem a transição (39:09). Por isso a preparação é agora, e não quando a turbulência chegar."
)

# Falas de Gates sobre a dificuldade de acordar as pessoas (a abertura do kit).
DIFICIL_ACORDAR = [
    {"fala": "I don't know why it's so hard to get across to people how profound that is",
     "pt": "Não sei por que é tão difícil fazer as pessoas entenderem o quanto isso é profundo.", "min": "19:09"},
    {"fala": "convincing people of how different this thing is, it's much harder than I expected",
     "pt": "Convencer as pessoas de como isso é diferente é muito mais difícil do que eu esperava.", "min": "1:07:16"},
    {"fala": "the perception of this is going to become the biggest political issue that there is",
     "pt": "A percepção disso vai virar o maior assunto político que existe.", "min": "23:16"},
    {"fala": "you could almost say it's the default case that we won't manage this transition well",
     "pt": "Quase dá para dizer que o caso padrão é não gerirmos bem essa transição.", "min": "39:09"},
]

# O limiar de Gates: quando uma função vira IA (17:30–18:20).
LIMIAR = [
    "qualidade: a IA faz melhor que a pessoa naquela função",
    "velocidade: faz mais rápido",
    "custo: os tokens custam menos de 10% do salário (Gates fala só do custo dos tokens)",
]

# Os três erros de quem avisa, e o que fazer no lugar (método "o despertador").
ERROS_AVISO = [
    {
        "erro": "Comparar com o PC ou com a internet (\"já passamos por isso\").",
        "por_que": "Gates diz que nenhuma comparação com tecnologia passada faz sentido e chama de "
                   "\"infinite IQ\" (1:06:32). A comparação acalma, e quem se acalma não se prepara.",
        "no_lugar": "Diga o que é diferente: é a primeira tecnologia que faz o trabalho de pensar.",
    },
    {
        "erro": "Falar do futuro em geral (\"a IA vai mudar tudo\").",
        "por_que": "O geral não tem dono. A pessoa concorda e volta à rotina. Gates só convence quando "
                   "mostra uma função concreta: programar, fechar a contabilidade, atender o telefone.",
        "no_lugar": "Mostre a função DELA passando no limiar: qualidade, velocidade e custo.",
    },
    {
        "erro": "Dar medo sem dar uma ação.",
        "por_que": "Gates diz que ouvir \"você não vai ter emprego\" desanima antes mesmo de acontecer "
                   "(22:33). Medo sem passo vira paralisia ou negação.",
        "no_lugar": "Feche com uma ação de 7 dias que ela consegue fazer sozinha.",
    },
]

PASSOS_DESPERTADOR = [
    ("1. A função dela", "Escolha UMA tarefa que a pessoa faz toda semana e pergunte: a IA já faz isso com "
                         "qualidade, mais rápido e por menos de 10% do custo? Se puder, mostre na frente dela."),
    ("2. A autoridade", "Um fato com fonte, curto: Bill Gates diz que em 2 anos o trabalho de escritório "
                        "muda muito, e admite que pode ser 4. Não exagere: o fato exato já assusta."),
    ("3. A ação de 7 dias", "Uma coisa só, que caiba numa semana. Sem ação, o aviso vira só medo."),
]

PERFIS = {
    "dono": {
        "quem": "dono de negócio",
        "tarefa": "o fechamento do mês, o atendimento ou a proposta comercial",
        "acao": "Rodar `python3 -m kit negocio` com as funções do negócio e escolher UMA para testar com um "
                "agente esta semana.",
    },
    "funcionario": {
        "quem": "quem trabalha em escritório",
        "tarefa": "o relatório, a planilha ou a resposta ao cliente que você faz toda semana",
        "acao": "Fazer a mesma tarefa da semana com a IA ao lado, conferir o resultado e anotar quanto tempo "
                "economizou.",
    },
    "familia": {
        "quem": "alguém da família",
        "tarefa": "o trabalho dela hoje (o que ela faz de segunda a sexta)",
        "acao": "Sentar 30 minutos juntos e pedir para a IA fazer uma tarefa real do trabalho dela. Só isso.",
    },
    "estudante": {
        "quem": "estudante",
        "tarefa": "a profissão que você está estudando para ter",
        "acao": "Perguntar a uma IA quais tarefas dessa profissão ela já faz, e escolher aprender a operar a "
                "IA nelas, em vez de competir com ela.",
    },
}

# Chat → agentes: o que muda (estratégico, não técnico).
CHAT_AGENTE = [
    {"pergunta": "Você usa a IA toda semana para alguma tarefa real do trabalho?",
     "chat": "conversa quando lembra", "agente": "faz parte da rotina"},
    {"pergunta": "Você já pediu a uma IA uma tarefa inteira (não uma resposta) e conferiu o resultado?",
     "chat": "pede respostas", "agente": "entrega tarefas e confere"},
    {"pergunta": "As instruções que funcionam ficam guardadas num arquivo, e não só na sua cabeça?",
     "chat": "repete o pedido toda vez", "agente": "o roteiro mora num arquivo"},
    {"pergunta": "Você já usou um agente no terminal (Claude Code, Codex ou parecido)?",
     "chat": "só a janela do chat", "agente": "o agente trabalha nos seus arquivos"},
    {"pergunta": "Alguma tarefa sua já roda sozinha e só te chama quando algo dá errado?",
     "chat": "tudo depende de você", "agente": "a rotina roda e te chama na exceção"},
]

ESTAGIOS = [
    (0, "dormindo", "Você ainda não usa a IA no trabalho. Comece pelo despertador em você mesmo: escolha uma "
                    "tarefa da semana e faça com a IA ao lado."),
    (1, "no chat", "Você conversa com a IA. O próximo passo é pedir uma tarefa inteira e conferir: veja em que "
                   "ano da IA você vive no Roadmap 2027."),
    (3, "no meio do caminho", "Você já entrega tarefas. Falta o terminal: o roteiro em arquivo, o agente "
                              "trabalhando nos seus arquivos. A escada AL1–AL5 do kit Revolução 2·20 tem um "
                              "exercício por degrau."),
    (5, "no agente", "Você já opera agentes. Agora a sua vez é acordar os outros: rode "
                     "`python3 -m kit acordar --perfil familia` e leve a conversa para alguém."),
]

# Negócio: tipos de função e a janela de cada um (leitura do INEMA a partir do limiar e dos prazos de Gates).
JANELAS = {
    ("tela", True): ("primeira janela", "2 a 4 anos",
                     "Leitura do INEMA a partir do limiar de Gates: função de tela onde dá para conferir o resultado "
                     "tende a passar no limiar primeiro."),
    ("tela", False): ("segunda janela", "depois da primeira",
                      "Tela sem resultado fácil de conferir também muda, mas mais devagar e com mais supervisão."),
    ("fisico", True): ("janela física", "4 a 6 anos",
                       "Gates fala em 4 anos para o trabalho manual e admite 6."),
    ("fisico", False): ("janela física", "4 a 6 anos",
                        "Gates fala em 4 anos para o trabalho manual e admite 6."),
    ("relacao", True): ("escolha", "você decide",
                        "Gates diz que grupos vão escolher onde NÃO usar IA (cuidar de crianças, preparar comida)."),
    ("relacao", False): ("escolha", "você decide",
                         "Gates diz que grupos vão escolher onde NÃO usar IA (cuidar de crianças, preparar comida)."),
}

PERGUNTA_CUSTO = ("Quando a IA fizer isto por menos de 10% do salário, você corta, realoca a pessoa ou usa a "
                  "folga para crescer? Decida antes que o concorrente decida por você.")
PERGUNTA_RECEITA = ("Se o seu cliente fizer isto sozinho com IA, por que ele ainda pagaria você? O que fica "
                    "mais valioso: confiança, responsabilidade, relação ou velocidade?")

ACAO_30 = {
    "primeira janela": "Teste esta função com um agente em 30 dias, com conferência humana em cada entrega.",
    "segunda janela": "Use a IA ao lado nesta função e escreva o critério de \"ficou bom\" que hoje está na cabeça de alguém.",
    "janela física": "Acompanhe os robôs do seu setor; digitalize antes o que é papel e planilha em volta dessa função.",
    "escolha": "Decida se esta função fica com pessoas por escolha e diga isso ao cliente: vira diferencial.",
}

# As 5 perguntas estratégicas (não técnicas) que valem para qualquer negócio.
ESTRATEGIA = [
    ("Valor", "O que o seu cliente paga hoje que a IA vai fazer de graça, e o que ele vai pagar mais caro?"),
    ("Equipe", "Quem da sua equipe vai operar agentes, e quando começa a aprender? Requalificar leva meses."),
    ("Continuidade", "Se um ataque digital parar o sistema amanhã, o negócio continua? Gates diz que ataques a "
                     "bancos, hospitais e empresas de todos os portes vão acontecer. Veja o kit PCN e PCV."),
    ("Dependência", "Em quem você depende para rodar a sua IA, e o que acontece se as regras mudarem? Gates "
                    "propõe que modelos avançados rodem só em ambientes monitorados."),
    ("Tempo", "Você está agindo como se tivesse 20 anos ou 2? A transição é longa, mas a primeira janela é curta."),
]

LINKS = {
    "roadmap2027": "https://inematds.github.io/roadmap2027/guia/",
    "revolucao": "https://inematds.github.io/revolucao-2-20/guia/",
    "pcn": "https://github.com/inematds/pcn-pcv",
    "guia": "https://inematds.github.io/2-20-inicio/guia/",
}
