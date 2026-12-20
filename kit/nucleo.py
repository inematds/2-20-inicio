"""Lógica do kit 2-20-inicio: linha do turmoil, despertador, chat → agente, mapa do negócio, pedido."""
import csv

from .dados import (ACAO_30, CHAT_AGENTE, DIFICIL_ACORDAR, ERROS_AVISO, ESTAGIOS, ESTRATEGIA, FONTE, FONTE_URL,
                    JANELAS, LEITURA, LIMIAR, LINHA, LINKS, PASSOS_DESPERTADOR, PERFIS, PERGUNTA_CUSTO,
                    PERGUNTA_RECEITA)

TIPOS = {"tela", "fisico", "relacao"}
SIM = {"s", "sim", "y", "yes", "1", "si", "sí", "true"}


def linha():
    out = [f"A linha do turmoil, segundo Bill Gates ({FONTE})", f"Fonte: {FONTE_URL}", ""]
    for item in LINHA:
        out.append(f"  {item['prazo']:>16}  {item['o_que']}")
        out.append(f"  {'':>16}  \"{item['fala']}\" ({item['min']})")
    out += ["", "São estimativas dele, contadas a partir da entrevista, não datas.", "", LEITURA]
    return "\n".join(out)


def acordar(perfil=None):
    out = ["Eu falo disso há anos. Agora Bill Gates também fala, e ele mesmo diz que é difícil acordar as pessoas:"]
    for f in DIFICIL_ACORDAR[:2]:
        out.append(f"  \"{f['fala']}\" ({f['min']})\n  → {f['pt']}")
    out += ["", "Os 3 erros de quem avisa:"]
    for i, e in enumerate(ERROS_AVISO, 1):
        out += [f"  {i}. {e['erro']}", f"     Por quê: {e['por_que']}", f"     No lugar: {e['no_lugar']}"]
    out += ["", "O despertador em 3 passos:"]
    for t, d in PASSOS_DESPERTADOR:
        out.append(f"  {t}: {d}")
    out += ["", "O limiar de Gates (quando uma função vira IA): " + "; ".join(LIMIAR) + "."]
    if perfil:
        out += ["", conversa(perfil)]
    else:
        out += ["", "Para a conversa pronta: python3 -m kit acordar --perfil dono|funcionario|familia|estudante"]
    return "\n".join(out)


def conversa(perfil):
    if perfil not in PERFIS:
        raise ValueError(f"perfil desconhecido: {perfil} (use {', '.join(PERFIS)})")
    p = PERFIS[perfil]
    return "\n".join([
        f"Conversa de 5 minutos com {p['quem']}:",
        f"  1. \"Me mostra {p['tarefa']}. Vamos ver se a IA já faz isso com qualidade, mais rápido e mais barato.\"",
        "     (faça na frente da pessoa; não descreva, mostre)",
        "  2. \"O Bill Gates disse ao The Economist que em uns 2 anos o trabalho de escritório muda muito, e no"
        " trabalho manual em uns 4. Ele mesmo admite que pode levar o dobro. Mesmo assim é rápido.\"",
        f"  3. \"Esta semana, faz só uma coisa: {p['acao']}\"",
    ])


def avaliar_chat_agente(respostas):
    if len(respostas) != len(CHAT_AGENTE):
        raise ValueError(f"preciso de {len(CHAT_AGENTE)} respostas")
    pontos = sum(1 for r in respostas if r)
    estagio = ESTAGIOS[0]
    for e in ESTAGIOS:
        if pontos >= e[0]:
            estagio = e
    falta = [c for c, r in zip(CHAT_AGENTE, respostas) if not r]
    return {"pontos": pontos, "estagio": estagio[1], "proximo": estagio[2], "falta": falta}


def relatorio_chat_agente(av):
    out = [f"Você está: {av['estagio']}  ({av['pontos']} de {len(CHAT_AGENTE)})", f"Próximo passo: {av['proximo']}"]
    if av["falta"]:
        out.append("O que ainda é chat e pode virar agente:")
        for c in av["falta"]:
            out.append(f"  - de \"{c['chat']}\" para \"{c['agente']}\"")
    out += ["", f"Em que ano da IA você vive: {LINKS['roadmap2027']}",
            f"A escada AL1–AL5 até o terminal: {LINKS['revolucao']}"]
    return "\n".join(out)


def ler_negocio(caminho):
    """CSV com colunas: funcao, tipo (tela|fisico|relacao), conferivel (s/n), lado (custo|receita)."""
    linhas = []
    with open(caminho, newline="", encoding="utf-8") as f:
        for n, row in enumerate(csv.DictReader(f), 2):
            row = {k.strip().lower(): (v or "").strip() for k, v in row.items() if k}
            tipo = row.get("tipo", "").lower()
            lado = row.get("lado", "custo").lower() or "custo"
            if not row.get("funcao"):
                raise ValueError(f"linha {n}: falta a coluna funcao")
            if tipo not in TIPOS:
                raise ValueError(f"linha {n}: tipo '{tipo}' inválido (use tela, fisico ou relacao)")
            if lado not in {"custo", "receita"}:
                raise ValueError(f"linha {n}: lado '{lado}' inválido (use custo ou receita)")
            linhas.append({"funcao": row["funcao"], "tipo": tipo,
                           "conferivel": row.get("conferivel", "n").lower() in SIM, "lado": lado})
    return linhas


def mapa(linhas):
    res = []
    for l in linhas:
        nome, quando, por_que = JANELAS[(l["tipo"], l["conferivel"])]
        res.append({**l, "janela": nome, "quando": quando, "por_que": por_que,
                    "pergunta": PERGUNTA_RECEITA if l["lado"] == "receita" else PERGUNTA_CUSTO,
                    "acao": ACAO_30[nome]})
    ordem = ["primeira janela", "segunda janela", "janela física", "escolha"]
    return sorted(res, key=lambda r: ordem.index(r["janela"]))


def relatorio_negocio(m):
    out = ["# Mapa estratégico do seu negócio (kit 2-20-inicio)", "",
           "Não é sobre qual ferramenta usar. É sobre o que muda no seu negócio, e quando.", "",
           "| função | janela | quando | ação em 30 dias |", "|---|---|---|---|"]
    for r in m:
        out.append(f"| {r['funcao']} | {r['janela']} | {r['quando']} | {r['acao']} |")
    out += ["", "## A pergunta de cada função", ""]
    for r in m:
        out.append(f"- **{r['funcao']}** ({r['lado']}): {r['pergunta']}")
    out += ["", "## As 5 perguntas que valem para qualquer negócio", ""]
    for t, q in ESTRATEGIA:
        out.append(f"- **{t}:** {q}")
    out += ["", f"Continuidade (PCN e PCV): {LINKS['pcn']}",
            "", f"Prazos: estimativas de Bill Gates ao The Economist ({FONTE_URL}). Janelas e ações: leitura do INEMA."]
    return "\n".join(out)


def pedido():
    return "\n".join([
        "Cole isto no Claude, no ChatGPT ou no Gemini:",
        "",
        "---",
        "Bill Gates disse ao The Economist que vem um período de menos de 20 anos de turbulência antes da",
        "abundância (ele admite que pode ser mais), com grande impacto nos empregos de escritório em uns 2 anos (ele admite 4) e no trabalho",
        "manual em uns 4 (ele admite 6). Uma função vira IA quando a IA faz com mais qualidade, mais rápido e",
        "com tokens custando menos de 10% do salário.",
        "",
        "Me ajude a me preparar, uma pergunta de cada vez:",
        "1. Pergunte o que eu faço (ou o que o meu negócio faz) e liste as funções principais.",
        "2. Para cada função, diga se é de tela e conferível, de tela e difícil de conferir, física ou de relação",
        "   entre pessoas, e qual janela de mudança ela tem.",
        "3. Para cada uma, me faça a pergunta estratégica: se for custo, corto, realoco ou cresço? Se for receita,",
        "   por que o cliente ainda me pagaria se fizesse sozinho com IA?",
        "4. Pergunte se eu uso a IA só no chat ou já com agentes, e diga o próximo passo.",
        "5. No fim, me dê UMA ação para os próximos 7 dias e um plano de 30 dias.",
        "Não invente números nem prazos que não estejam aqui. Diga quando algo for opinião sua.",
        "---",
    ])


def markdown():
    out = ["# A linha do turmoil — o que Bill Gates disse e quando", "",
           f"Fonte: [{FONTE}]({FONTE_URL}). Cada linha tem o minuto da fala, para você conferir.", "",
           "| prazo | o que Gates considera possível | fala | minuto |", "|---|---|---|---|"]
    for i in LINHA:
        out.append(f"| {i['prazo']} | {i['o_que']} | \"{i['fala']}\" | {i['min']} |")
    out += ["", "São estimativas pessoais dele, contadas a partir da entrevista. Ele admite errar por um fator de dois.",
            "", "## A leitura do INEMA", "", LEITURA, "", "## Por que é tão difícil acordar as pessoas", ""]
    for f in DIFICIL_ACORDAR:
        out.append(f"- \"{f['fala']}\" ({f['min']}) — {f['pt']}")
    out += ["", "## Ficou de fora, de propósito", "",
            "A entrevista também trata de bioterrorismo, de Elon Musk, da USAID e de temas pessoais. Este kit fica",
            "no que ajuda você a se preparar: prazos, trabalho, negócio e o jeito de avisar os outros.", ""]
    return "\n".join(out)
