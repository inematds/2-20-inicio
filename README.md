# 2·20 Início — os 2 anos de agitação e os 20 de transição

[![2·20 Início: Bill Gates também fala agora. Como acordar você e o seu negócio](guia/assets/banner.jpg)](https://inematds.github.io/2-20-inicio/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Eu falo disso há anos. Agora Bill Gates também fala: ao The Economist, ele previu **menos de 20 anos de turbulência
(turmoil)** antes de um mundo de abundância, com grande impacto nos empregos de escritório em uns **2 anos** e no
trabalho manual em uns **4**. Este kit grátis do INEMA mostra esses prazos com o minuto de cada fala, ensina a
**acordar as pessoas** sem só dar medo, diz se você está no **chat ou já nos agentes** e monta o **mapa estratégico
do seu negócio**: o que muda, quando, e a decisão que você precisa tomar. Não precisa programar: comandos prontos
com Python 3.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/2-20-inicio/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=tjeFT0ODMTI

## 🛠️ Construir do zero

Da pasta vazia ao kit funcionando, com os prompts para o Claude Code ou o Codex: **[PLAYBOOK.md](PLAYBOOK.md)**.

## Sem terminal? Cole o pedido na sua IA

No guia, o botão "Copiar o pedido" copia o texto para você colar no Claude, no ChatGPT ou no Gemini
(quem tem o kit também o vê com `python3 -m kit pedido`). O pedido faz as perguntas sobre o seu trabalho ou negócio, uma de cada vez, e entrega uma ação de 7 dias e um plano
de 30. O texto completo também está no guia, com o botão "Copiar".

## Quanto custa

O guia e o kit são grátis. O pedido pronto funciona numa IA de conversa, na versão grátis ou paga. Se você assina uma IA, ele gasta o limite do seu plano. Para preços de assinatura, confira o preço no site oficial. O kit não cobra por uso.

- **🧠 IA:** Faz as perguntas do pedido colado, monta a ação de 7 dias e o plano de 30, e ajuda a listar as funções do negócio. Gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Mostra os prazos, o teste chat ou agente, as conversas prontas e o mapa do negócio. Roda com Python no seu computador, sem gastar IA.

## O que vem no kit

Este kit serve para você entender o que a IA pode mudar no seu trabalho e no seu negócio, avisar quem está perto e escolher o próximo passo. Para isso, você recebe:

**As peças principais**

- **[O pedido para colar na sua IA](kit/nucleo.py)**: faz a IA perguntar sobre o seu trabalho, uma coisa por vez, e pede uma ação de 7 dias e um plano de 30.
- **[A linha do turmoil](LINHA.md)**: mostra 7 prazos estimados na entrevista, cada um com a fala em inglês e o minuto, e separa a leitura do INEMA.
- **[O despertador](kit/nucleo.py)**: mostra 3 erros de quem avisa, 3 passos para avisar melhor e uma ação para a pessoa fazer na semana.
- **[As conversas de 5 minutos](kit/dados.py)**: trazem falas prontas para 4 perfis: dono de negócio, quem trabalha em escritório, família e estudante.
- **[O teste chat ou agente](kit/nucleo.py)**: faz 5 perguntas de sim ou não, diz em qual de 4 estágios você está e aponta o próximo passo.
- **[O mapa do negócio](kit/nucleo.py)**: lê a lista de funções do seu negócio e mostra quando cada uma tende a mudar, uma pergunta e uma ação de 30 dias.
- **[As 5 perguntas estratégicas](kit/dados.py)**: fecham o mapa com o que decidir sobre valor, equipe, continuidade, dependência e tempo.

**O que vem junto**

- **[A planilha de exemplo](exemplo/negocio.csv)**: traz 6 funções de um negócio fictício para você testar o mapa e trocar pelas suas.
- **[O resumo da entrevista](fonte/Bill_Gates_Turmoil_INEMA.pdf)**: reúne em um PDF de 6 páginas, em português, as previsões que deram origem ao kit.
- **[O playbook](PLAYBOOK.md)**: ensina a construir o kit do zero, em 9 passos, com pedidos prontos para a IA e como conferir cada etapa.
- **[Os testes automáticos](tests/test_kit.py)**: conferem em 26 checagens se os prazos têm fala e minuto e se o teste, as conversas e o mapa respondem certo.

---

## O processo, do início ao fim

| passo | o quê | comando | quem |
|---|---|---|---|
| 1 | Ler a linha do turmoil: os prazos de Gates, com o minuto | `python3 -m kit linha` | 🧠 você |
| 2 | Ver se você está no chat ou no agente (5 perguntas) | `python3 -m kit chat-agente` | 🧠 você + ⚙️ kit |
| 3 | Listar as funções do seu negócio num CSV (a IA ajuda) | copiar `exemplo/negocio.csv` → `minhas-funcoes.csv` | 🧠 você + 🤖 IA |
| 4 | Gerar o mapa estratégico | `python3 -m kit negocio minhas-funcoes.csv > mapa.md` | ⚙️ kit |
| 5 | Decidir: corto, realoco ou cresço; por que o cliente ainda me paga | ler `mapa.md` | 🧠 você |
| 6 | Acordar alguém: a conversa de 5 minutos pronta | `python3 -m kit acordar --perfil familia` | 🧠 você |
| 7 | Subir até o terminal e os agentes | [Revolução 2·20](https://inematds.github.io/revolucao-2-20/guia/) · [Roadmap 2027](https://inematds.github.io/roadmap2027/guia/) | 🧠 você + 🤖 IA |
| 8 | Refazer daqui a 3 meses | `python3 -m kit chat-agente` | 🧠 você |

## Começar em 1 minuto

```bash
git clone https://github.com/inematds/2-20-inicio && cd 2-20-inicio
python3 -m kit linha
python3 -m kit chat-agente --respostas ssnnn
python3 -m kit negocio exemplo/negocio.csv
python3 -m kit acordar --perfil dono
python3 -m unittest discover -s tests      # 26 testes
```

## Instalação técnica

- **Pré-requisito:** Python 3.8 ou mais novo. Nada para instalar com pip.
- **Testes:** `python3 -m unittest discover -s tests` (26 testes: a linha tem fala e minuto em cada item e separa a
  leitura do INEMA; o `LINHA.md` está em dia; os 4 perfis do despertador; os estágios do chat → agente; as janelas
  do negócio, os erros de CSV e as 5 perguntas estratégicas; o pedido não inventa).

| arquivo | o quê |
|---|---|
| `kit/dados.py` | a fonte única: a linha do turmoil com falas e minutos, o despertador, as perguntas, as janelas do negócio |
| `kit/nucleo.py` | a lógica dos comandos |
| `python3 -m kit linha` | os prazos de Gates e a leitura do INEMA, separada |
| `python3 -m kit acordar [--perfil dono\|funcionario\|familia\|estudante]` | os 3 erros de quem avisa, o despertador em 3 passos e a conversa pronta |
| `python3 -m kit chat-agente [--respostas ssnnn]` | 5 perguntas → dormindo, no chat, no meio do caminho ou no agente |
| `python3 -m kit negocio <csv>` | o mapa estratégico (markdown): janela de cada função, a pergunta e a ação de 30 dias |
| `python3 -m kit pedido` | o pedido para colar no Claude, ChatGPT ou Gemini |
| `LINHA.md` | a linha em texto (gerado: `python3 -m kit markdown > LINHA.md`) |
| `exemplo/negocio.csv` | um negócio fictício para testar |
| `fonte/Bill_Gates_Turmoil_INEMA.pdf` | o resumo INEMA da entrevista (6 páginas) |

**O CSV do negócio** tem 4 colunas: `funcao`, `tipo` (`tela`, `fisico` ou `relacao`), `conferivel` (`s` se dá para
conferir se ficou bom) e `lado` (`custo` ou `receita`).

## Como o kit decide

- **Primeira janela (2 a 4 anos):** função de tela cujo resultado dá para conferir. Gates diz que uma função vira IA
  quando ela faz com mais qualidade, mais rápido e com tokens a menos de 10% do salário.
- **Segunda janela:** tela, mas difícil de conferir. Muda depois e com mais supervisão.
- **Janela física (4 a 6 anos):** Gates fala em 4 anos para o trabalho manual e admite 6.
- **Escolha:** relação entre pessoas. Gates diz que grupos vão escolher onde não usar IA.
- As janelas e as ações são leitura do INEMA; os prazos são de Gates.

## Baseado em

[The full Bill Gates interview: the AI risks no government is ready for](https://www.youtube.com/watch?v=AMhMZsPBm-g),
The Economist (The Insider), dezembro de 2026. Cada fala do kit tem o minuto em [LINHA.md](LINHA.md). Ficaram de fora,
de propósito, bioterrorismo em detalhe e temas pessoais e políticos que não ajudam você a se preparar.

## Licença

MIT. Grátis no [inema.club](https://inema.club).
