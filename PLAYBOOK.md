# PLAYBOOK — 2·20 Início, da pasta vazia ao kit funcionando

**🇧🇷 Português** · guia: https://inematds.github.io/2-20-inicio/guia/ · kit: https://github.com/inematds/2-20-inicio

## 1. O que você vai construir

Um kit de linha de comando, em Python puro, que transforma uma entrevista longa (Bill Gates ao The Economist) em
quatro ferramentas para quem quer se preparar: a **linha do turmoil** (cada prazo com a fala e o minuto), o
**despertador** (como avisar alguém sem só dar medo), o teste **chat ou agente** e o **mapa estratégico do
negócio**, mais um **pedido** para colar em qualquer IA. Tudo sai de **um arquivo só de dados** (`kit/dados.py`),
para que nenhuma fala fique sem fonte e a leitura de quem escreve fique separada do que a fonte disse.

O padrão serve para qualquer kit "fonte longa → decisões": entrevista, relatório, palestra.

```mermaid
flowchart LR
  F[Entrevista + transcrição<br/>com minutos] --> D[kit/dados.py<br/>fonte única]
  D --> N[kit/nucleo.py<br/>a lógica]
  N --> CLI[python3 -m kit ...]
  CLI --> L[linha]
  CLI --> A[acordar]
  CLI --> C[chat-agente]
  CLI --> NG[negocio CSV → mapa.md]
  CLI --> P[pedido para a IA]
  CLI --> M[markdown → LINHA.md]
  D --> T[tests/ 26 testes]
```

## 2. Antes de começar

| item | o quê |
|---|---|
| Python | 3.8 ou mais novo, só a biblioteca padrão (nada de `pip install`) |
| Agente | Claude Code ou Codex (opcional: os prompts abaixo constroem cada arquivo) |
| Fonte | a transcrição da entrevista com os minutos (a nossa foi feita com o Whisper do inemavox) |
| Custo | R$ 0 além da sua assinatura da IA (20/12/2026) |
| Testado em | Linux, Python 3.12.3, 20/12/2026 |

**Termos:** *agente* = IA que trabalha nos seus arquivos e roda comandos, pedindo licença (Claude Code, Codex).
*CLI* = programa que você usa digitando comandos no terminal. *CSV* = planilha salva como texto, com vírgulas.

## 3. A árvore final

```
2-20-inicio/
├── kit/
│   ├── __init__.py      # marca a pasta como pacote Python
│   ├── __main__.py      # a CLI: python3 -m kit <comando>
│   ├── dados.py         # FONTE ÚNICA: falas, minutos, perfis, perguntas, janelas
│   └── nucleo.py        # a lógica de cada comando (sem dados soltos)
├── tests/test_kit.py    # 26 testes (unittest)
├── exemplo/negocio.csv  # um negócio fictício para testar o mapa
├── fonte/               # o resumo em PDF da entrevista
├── LINHA.md             # gerado: python3 -m kit markdown > LINHA.md
├── README.md            # o que é + o processo + instalação técnica
├── PLAYBOOK.md          # este arquivo
└── guia/                # a página (landing + guia de uso, PT/EN/ES)
```

## 4. Passos

### Passo 1 — A pasta e o pacote
- **Objetivo:** ter um pacote Python que roda com `python3 -m kit`.
- **Quem:** 🧠 você.
```bash
mkdir -p ~/projetos/2-20-inicio/{kit,tests,exemplo,fonte} && cd ~/projetos/2-20-inicio
git init
printf '"""Kit 2·20 Início (INEMA)."""\n' > kit/__init__.py
printf '__pycache__/\n*.pyc\nminhas-*.csv\n' > .gitignore
```
- **Conferência:** `python3 -c "import kit; print(kit.__doc__)"` → `Kit 2·20 Início (INEMA).`

### Passo 2 — A fonte única (`kit/dados.py`)
- **Objetivo:** pôr TODO o conteúdo num arquivo só: a linha do turmoil, a leitura do INEMA separada, as falas
  sobre a dificuldade de acordar as pessoas, o limiar (qualidade, velocidade, custo), os 3 erros de quem avisa, os 3
  passos do despertador, os 4 perfis, as 5 perguntas do chat → agente, os estágios, as janelas do negócio, as 5
  perguntas estratégicas e os links.
- **Quem:** 🤖 Claude Code/Codex, com 🧠 você conferindo cada fala no vídeo.
- **Prompt:**
```text
Leia a transcrição da entrevista em fonte/ (com os minutos). Crie kit/dados.py com estas constantes:
FONTE, FONTE_URL; LINHA = lista de dicionários {prazo, o_que, fala, min, quem} com cada prazo que Gates deu
(fala = trecho EXATO em inglês, min = minuto da fala, quem = "Gates"); LEITURA = a leitura do INEMA em texto,
dizendo que é leitura e não fala de Gates; DIFICIL_ACORDAR = falas {fala, pt, min} sobre como é difícil convencer
as pessoas; LIMIAR; ERROS_AVISO {erro, por_que, no_lugar}; PASSOS_DESPERTADOR; PERFIS (dono, funcionario,
familia, estudante: {quem, tarefa, acao}); CHAT_AGENTE (5 perguntas {pergunta, chat, agente}); ESTAGIOS
(limiar de "sins", nome, próximo passo); JANELAS[(tipo, conferivel)] = (janela, quando, por que), com tipo em
tela/fisico/relacao; PERGUNTA_CUSTO, PERGUNTA_RECEITA, ACAO_30 por janela; ESTRATEGIA (Valor, Equipe,
Continuidade, Dependência, Tempo); LINKS. Não invente fala nem prazo: só o que está na transcrição, com o
minuto. Prazo é estimativa dele, nunca data. Deixe de fora bioterrorismo em detalhe e temas pessoais.
Não mexa em outros arquivos.
```
- **Arquivo:** `kit/dados.py` no repo (≈220 linhas). O trecho que importa — cada prazo tem fala e minuto:
```python
{
    "prazo": "2 anos",
    "o_que": "Grande impacto nos empregos de escritório (contabilidade, atendimento, processamento de "
             "documentos). Programação já foi a primeira profissão alcançada.",
    "fala": "these things are now better than I was at my peak at writing code",
    "min": "17:30",
    "quem": "Gates",
},
```
- **Conferência:** `python3 -c "from kit.dados import LINHA; print(len(LINHA), all(x['fala'] and x['min'] for x in LINHA))"` → `7 True`

### Passo 3 — A lógica (`kit/nucleo.py`)
- **Objetivo:** uma função por comando, lendo só de `dados.py`.
- **Quem:** 🤖 Claude Code/Codex.
- **Prompt:**
```text
Crie kit/nucleo.py, só com a biblioteca padrão, lendo tudo de kit/dados.py (nenhum texto de conteúdo solto aqui):
linha() → texto com cada prazo, o que, a fala e o minuto, e a LEITURA no fim, separada;
acordar(perfil=None) → as falas de DIFICIL_ACORDAR, os 3 erros e os 3 passos; com perfil, conversa(perfil);
avaliar_chat_agente(respostas: lista de bool) → {sins, estagio, proximo, faltam}; relatorio_chat_agente(av);
ler_negocio(caminho_csv) → lista de {funcao, tipo, conferivel, lado}, com ValueError dizendo a linha quando
faltar funcao ou o tipo/lado for inválido; mapa(linhas) → janela, quando, pergunta e ação de cada função,
ordenado pela janela; relatorio_negocio(mapa) → markdown com a tabela, a pergunta de cada função e as 5
perguntas de ESTRATEGIA; pedido() → o texto para colar numa IA, que só usa números de dados.py e manda a IA
avisar quando algo for opinião; markdown() → o LINHA.md.
```
- **Arquivo:** `kit/nucleo.py` no repo (≈160 linhas). A regra que define a janela vem do dado, não do código:
```python
def mapa(linhas):
    res = []
    for l in linhas:
        nome, quando, por_que = JANELAS[(l["tipo"], l["conferivel"])]
        ...
```
- **Conferência:** `python3 -c "from kit import nucleo; print(nucleo.avaliar_chat_agente([True,True,False,False,False])['estagio'])"` → `no chat`

### Passo 4 — A CLI (`kit/__main__.py`)
- **Objetivo:** os comandos `linha`, `acordar [--perfil]`, `chat-agente [--respostas]`, `negocio <csv>`,
  `pedido` e `markdown`.
- **Quem:** 🤖 Claude Code/Codex.
- **Prompt:**
```text
Crie kit/__main__.py com argparse (prog "python3 -m kit") e os subcomandos linha, acordar (--perfil com as
chaves de PERFIS), chat-agente (--respostas com 5 letras s/n; sem a opção, pergunta uma a uma), negocio <csv>,
pedido e markdown. Erro de entrada (respostas erradas, CSV inválido) imprime a mensagem no stderr e sai com 2.
```
- **Arquivo:** `kit/__main__.py` no repo (55 linhas).
- **Conferência:** `python3 -m kit chat-agente --respostas ssnnn | head -1` → `Você está: no chat  (2 de 5)`
  e `python3 -m kit chat-agente --respostas ss; echo $?` → a mensagem de erro e `2`.

### Passo 5 — O exemplo do negócio
- **Objetivo:** um CSV fictício para testar o mapa.
- **Quem:** 🧠 você (ou a IA, a partir do que o seu negócio faz).
- **Arquivo completo** `exemplo/negocio.csv`:
```csv
funcao,tipo,conferivel,lado
Fechamento contábil do mês,tela,s,custo
Atendimento por WhatsApp e telefone,tela,s,custo
Propostas comerciais,tela,n,receita
Consultoria ao cliente,relacao,n,receita
Entrega e estoque,fisico,n,custo
Posts e anúncios,tela,n,custo
```
- **Conferência:** `python3 -m kit negocio exemplo/negocio.csv | grep -c "| primeira janela |"` → `2`

### Passo 6 — Os testes
- **Objetivo:** travar o que não pode quebrar: fala e minuto em cada prazo, leitura do INEMA separada, `LINHA.md`
  em dia, os 4 perfis, os estágios, as janelas e os erros do CSV, e o pedido sem número inventado.
- **Quem:** 🤖 Claude Code/Codex.
- **Prompt:**
```text
Crie tests/test_kit.py com unittest (sem dependências). Teste: cada item de LINHA tem fala e minuto e quem =
"Gates"; a LEITURA diz que é leitura; LINHA.md é igual a `python3 -m kit markdown`; acordar --perfil gera
conversa para os 4 perfis e fecha com uma ação; chat-agente dá o estágio certo para 0, 2, 3 e 5 "sins" e sai
com 2 em resposta inválida; negocio classifica o exemplo nas 4 janelas e dá erro com o número da linha em CSV
ruim; o relatório traz as 5 perguntas estratégicas; o pedido só cita números que estão em dados.py.
```
- **Arquivo:** `tests/test_kit.py` no repo.
- **Conferência:** `python3 -m kit markdown > LINHA.md && python3 -m unittest discover -s tests 2>&1 | tail -1` → `OK`
  (26 testes).

### Passo 7 — O README e o guia
- **Objetivo:** o README com "O que é", o pedido, "O processo, do início ao fim" e "Instalação técnica"; e a
  página do guia em `guia/` (PT, `en/`, `es/`), sem nenhum comando.
- **Quem:** 🤖 Claude Code/Codex pela skill `projetos-landing-guia` do INEMA; 🧠 você aprova.
- **Conferência:** `python3 ~/projetos/wifi/scripts/pronto-para-revisar.py ~/projetos/2-20-inicio/guia` →
  `PRONTO` (com o site já publicado, porque ele confere os links).

### Passo 8 — Publicar
- **Objetivo:** o kit no GitHub e o guia no GitHub Pages, publicado por GitHub Actions.
- **Quem:** 🧠 você.
```bash
git add -A && git commit -m "kit 2-20-inicio" && git push
gh api -X POST repos/<conta>/2-20-inicio/pages -f build_type=workflow
```
  O arquivo `.github/workflows/pages.yml` faz o deploy a cada push na `main`.
- **Conferência:** `curl -s -o /dev/null -w "%{http_code}" https://<conta>.github.io/2-20-inicio/guia/` → `200`

## 5. Agendamento e monitoramento

O kit não roda sozinho: é uma consulta que você faz. O único "agendamento" é humano: **refazer
`python3 -m kit chat-agente` daqui a 3 meses** (passo 8 do README) e reabrir o mapa quando o negócio mudar. Se a
fonte ganhar fala nova (outra entrevista), ela entra em `dados.py` com o minuto, e `python3 -m kit markdown >
LINHA.md` atualiza a linha; o teste de `LINHA.md` avisa se você esquecer.

## 6. Quando der errado

| sintoma | causa | correção |
|---|---|---|
| teste de `LINHA.md` falha | mudou `dados.py` e não regenerou | `python3 -m kit markdown > LINHA.md` |
| `erro: linha 3: tipo 'digital' inválido (use tela, fisico ou relacao)` | tipo fora da lista | use `tela`, `fisico` ou `relacao` (o kit já ignora maiúsculas e espaços nas pontas) |
| fala citada não bate com o vídeo | trecho copiado de resumo, não da transcrição | confira no minuto e troque em `dados.py` (em 20/12/2026 três falas foram corrigidas assim, com a transcrição do Whisper) |
| `ModuleNotFoundError: kit` | comando rodado fora da raiz do repo | `cd` para a pasta do kit antes |

## 7. Próximos passos

- **Outra fonte, mesmo kit:** troque `dados.py` por outra entrevista ou relatório (mantendo fala + minuto + quem)
  e o resto funciona igual.
- **O seu negócio:** copie `exemplo/negocio.csv` para `minhas-funcoes.csv` (fica fora do git) e rode
  `python3 -m kit negocio minhas-funcoes.csv > mapa.md`.
- **Subir até os agentes:** [Revolução 2·20](https://inematds.github.io/revolucao-2-20/guia/) ·
  [Roadmap 2027](https://inematds.github.io/roadmap2027/guia/) · continuidade com [PCN e PCV](https://github.com/inematds/pcn-pcv).
