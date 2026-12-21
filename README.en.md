# 2·20 Início — the 2 years of upheaval and the 20 years of transition

[![2·20 Início: Bill Gates is talking about it now, too. How to wake yourself and your business up](guia/assets/banner-en.jpg)](https://inematds.github.io/2-20-inicio/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

I've been talking about this for years. Now Bill Gates is talking about it, too. Speaking to The Economist, he predicted **less than 20 years of
turmoil** before a world of abundance, with a major impact on office jobs in about **2 years** and on
manual work in about **4**. This free INEMA kit shows those timelines and gives you a timestamp for each quote. It teaches you how to
**wake people up** without simply scaring them, tells you whether you're **using chat or already working with agents**, and builds a **strategic map
for your business** showing what changes, when it changes, and what decision you need to make. You can run the ready-to-use
commands with Python 3, with no programming required.

## 📖 User guide

Full guide (landing page + walkthrough) at **https://inematds.github.io/2-20-inicio/guia/en/**

🎬 Video: https://www.youtube.com/watch?v=tjeFT0ODMTI

## 🛠️ Build from scratch

Go from an empty folder to a working kit with prompts for Claude Code or Codex in **[PLAYBOOK.md](PLAYBOOK.md) (in Portuguese)**.

## No terminal? Paste the prompt into your AI

In the guide, the "Copy the prompt" button copies the text for you to paste into Claude, ChatGPT or Gemini
(if you have the kit, you can also see it with `python3 -m kit pedido`). The prompt asks about your work or business one question at a time and gives you a 7-day action and a
30-day plan. The full text is also in the guide, where you can use the "Copy" button.

---

## The process from start to finish

| step | what | command | who |
|---|---|---|---|
| 1 | Read the turmoil timeline with Gates's predictions and their timestamps | `python3 -m kit linha` | 🧠 you |
| 2 | Find out whether you're using chat or agents (5 questions) | `python3 -m kit chat-agente` | 🧠 you + ⚙️ kit |
| 3 | List your business functions in a CSV (AI can help) | copy `exemplo/negocio.csv` → `minhas-funcoes.csv` | 🧠 you + 🤖 AI |
| 4 | Generate the strategic map | `python3 -m kit negocio minhas-funcoes.csv > mapa.md` | ⚙️ kit |
| 5 | Decide whether to cut, reassign, or grow and ask why customers will still pay you | read `mapa.md` | 🧠 you |
| 6 | Wake someone up with a ready-to-use 5-minute conversation | `python3 -m kit acordar --perfil familia` | 🧠 you |
| 7 | Move up to the terminal and agents | [Revolução 2·20](https://inematds.github.io/revolucao-2-20/guia/) · [Roadmap 2027](https://inematds.github.io/roadmap2027/guia/) | 🧠 you + 🤖 AI |
| 8 | Do it again in 3 months | `python3 -m kit chat-agente` | 🧠 you |

## Get started in 1 minute

```bash
git clone https://github.com/inematds/2-20-inicio && cd 2-20-inicio
python3 -m kit linha
python3 -m kit chat-agente --respostas ssnnn
python3 -m kit negocio exemplo/negocio.csv
python3 -m kit acordar --perfil dono
python3 -m unittest discover -s tests      # 26 tests
```

## Technical setup

- **Prerequisite:** Python 3.8 or later. Nothing to install with pip.
- **Tests:** `python3 -m unittest discover -s tests` (26 tests cover quotes and timestamps for every timeline entry,
  clear attribution of INEMA's interpretation, an up-to-date `LINHA.md`, the 4 wake-up profiles, the stages from
  chat → agent, the business time windows, CSV errors, the 5 strategic questions, and whether the prompt avoids making things up).

| file | what |
|---|---|
| `kit/dados.py` | the single source for the turmoil timeline with quotes and timestamps, the wake-up guide, the questions, and the business time windows |
| `kit/nucleo.py` | the command logic |
| `python3 -m kit linha` | Gates's timelines alongside INEMA's own interpretation |
| `python3 -m kit acordar [--perfil dono\|funcionario\|familia\|estudante]` | 3 mistakes people make when warning others, a 3-step wake-up guide, and a ready-to-use conversation |
| `python3 -m kit chat-agente [--respostas ssnnn]` | 5 questions → still asleep, using chat, partway there, or using agents |
| `python3 -m kit negocio <csv>` | the strategic map (markdown) with a time window for each function, a question, and a 30-day action |
| `python3 -m kit pedido` | the prompt to paste into Claude, ChatGPT, or Gemini |
| `LINHA.md` | the timeline in text form (generated with `python3 -m kit markdown > LINHA.md`) |
| `exemplo/negocio.csv` | a fictional business to test with |
| `fonte/Bill_Gates_Turmoil_INEMA.pdf` | INEMA's summary of the interview (6 pages) |

**The business CSV** has 4 columns: `funcao`, `tipo` (`tela`, `fisico`, or `relacao`), `conferivel` (`s` if you can
verify the quality of the result), and `lado` (`custo` or `receita`).

## How the kit decides

- **First window (2 to 4 years):** screen-based work whose results can be verified. Gates says AI takes over a function
  when it can do it better and faster, with tokens costing less than 10% of the salary.
- **Second window:** screen-based work with results that are difficult to verify. It changes later and requires more oversight.
- **Physical work window (4 to 6 years):** Gates estimates 4 years for manual work and allows for 6.
- **Choice:** work that depends on relationships between people. Gates says groups will choose where to forgo AI.
- INEMA provides the time windows and actions based on Gates's predictions.

## Based on

[The full Bill Gates interview: the AI risks no government is ready for](https://www.youtube.com/watch?v=AMhMZsPBm-g),
The Economist (The Insider), December 2026. Every quote in the kit has a timestamp in [LINHA.md](LINHA.md) (in Portuguese). The kit
deliberately leaves out detailed discussion of bioterrorism and personal and political topics that don't help you prepare.

## License

MIT. Free at [inema.club](https://inema.club).