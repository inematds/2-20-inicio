# 2·20 Início — los 2 años de agitación y los 20 de transición

[![2·20 Início: Bill Gates también habla de esto ahora. Cómo despertar y preparar tu negocio](guia/assets/banner-es.jpg)](https://inematds.github.io/2-20-inicio/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Llevo años hablando de esto. Ahora Bill Gates también habla del tema: en una entrevista con The Economist, pronosticó **menos de 20 años de turbulencia
(turmoil)** antes de llegar a un mundo de abundancia, con un gran impacto en los empleos de oficina en unos **2 años** y en el
trabajo manual en unos **4**. Este kit gratuito de INEMA muestra esos plazos con el minuto de cada declaración, te enseña a
**despertar a las personas** sin limitarte a asustarlas, te dice si sigues en el **chat o ya usas agentes** y traza el **mapa estratégico
de tu negocio**: qué cambia, cuándo y qué decisión tienes que tomar. Puedes usarlo sin saber programar: los comandos están listos
para ejecutar con Python 3.

## 📖 Guía de uso

Guía completa (página de presentación + instrucciones paso a paso): **https://inematds.github.io/2-20-inicio/guia/es/**

🎬 Video: https://www.youtube.com/watch?v=tjeFT0ODMTI

## 🛠️ Construir desde cero

De una carpeta vacía a un kit que funciona, con los prompts para Claude Code o Codex: **[PLAYBOOK.md](PLAYBOOK.md) (en portugués)**.

## ¿Sin terminal? Pega la instrucción en tu IA

En la guía, el botón "Copiar la instrucción" copia el texto para pegarlo en Claude, ChatGPT o Gemini
(si tienes el kit, también la ves con `python3 -m kit pedido`). La instrucción hace preguntas sobre tu trabajo o negocio, una por una, y te propone una acción de 7 días y un plan
de 30. El texto completo también está en la guía, con el botón «Copiar».

---

## El proceso, de principio a fin

| paso | qué | comando | quién |
|---|---|---|---|
| 1 | Leer la cronología del turmoil: los plazos de Gates, con el minuto de cada declaración | `python3 -m kit linha` | 🧠 tú |
| 2 | Ver si sigues en el chat o ya usas agentes (5 preguntas) | `python3 -m kit chat-agente` | 🧠 tú + ⚙️ kit |
| 3 | Listar las funciones de tu negocio en un CSV (la IA te ayuda) | copiar `exemplo/negocio.csv` → `minhas-funcoes.csv` | 🧠 tú + 🤖 IA |
| 4 | Generar el mapa estratégico | `python3 -m kit negocio minhas-funcoes.csv > mapa.md` | ⚙️ kit |
| 5 | Decidir si recorto, reasigno o amplío y por qué el cliente me sigue pagando | leer `mapa.md` | 🧠 tú |
| 6 | Despertar a alguien con una conversación de 5 minutos ya preparada | `python3 -m kit acordar --perfil familia` | 🧠 tú |
| 7 | Pasar a la terminal y a los agentes | [Revolución 2·20](https://inematds.github.io/revolucao-2-20/guia/) · [Roadmap 2027](https://inematds.github.io/roadmap2027/guia/) | 🧠 tú + 🤖 IA |
| 8 | Repetir dentro de 3 meses | `python3 -m kit chat-agente` | 🧠 tú |

## Empezar en 1 minuto

```bash
git clone https://github.com/inematds/2-20-inicio && cd 2-20-inicio
python3 -m kit linha
python3 -m kit chat-agente --respostas ssnnn
python3 -m kit negocio exemplo/negocio.csv
python3 -m kit acordar --perfil dono
python3 -m unittest discover -s tests      # 26 pruebas
```

## Instalación técnica

- **Requisito previo:** Python 3.8 o posterior. No hace falta instalar nada con pip.
- **Pruebas:** `python3 -m unittest discover -s tests` (26 pruebas que comprueban que cada entrada de la cronología incluye la declaración y su minuto y distingue la
  interpretación de INEMA, que `LINHA.md` está al día, que funcionan los 4 perfiles del despertador, las etapas del chat → agente, los plazos
  del negocio, el manejo de errores del CSV y las 5 preguntas estratégicas, y que la instrucción no inventa datos).

| archivo | qué |
|---|---|
| `kit/dados.py` | la fuente única de la cronología del turmoil con declaraciones y minutos, el despertador, las preguntas y los plazos del negocio |
| `kit/nucleo.py` | la lógica de los comandos |
| `python3 -m kit linha` | los plazos de Gates, con la interpretación de INEMA por separado |
| `python3 -m kit acordar [--perfil dono\|funcionario\|familia\|estudante]` | los 3 errores de quien da el aviso, el despertador en 3 pasos y la conversación ya preparada |
| `python3 -m kit chat-agente [--respostas ssnnn]` | 5 preguntas → dormido, en el chat, a medio camino o usando agentes |
| `python3 -m kit negocio <csv>` | el mapa estratégico (markdown) con el plazo de cada función, la pregunta y la acción de 30 días |
| `python3 -m kit pedido` | la instrucción para pegar en Claude, ChatGPT o Gemini |
| `LINHA.md` | la cronología en texto (se genera con `python3 -m kit markdown > LINHA.md`) |
| `exemplo/negocio.csv` | un negocio ficticio para hacer pruebas |
| `fonte/Bill_Gates_Turmoil_INEMA.pdf` | el resumen de la entrevista elaborado por INEMA (6 páginas) |

**El CSV del negocio** tiene 4 columnas: `funcao`, `tipo` (`tela`, `fisico` o `relacao`), `conferivel` (`s` si se puede
comprobar que el resultado es bueno) y `lado` (`custo` o `receita`).

## Cómo decide el kit

- **Primer plazo (de 2 a 4 años):** función que se realiza frente a una pantalla y cuyo resultado se puede comprobar. Gates dice que la IA asume una función
  cuando puede hacerla con mayor calidad, más rápido y con un coste en tokens inferior al 10% del salario.
- **Segundo plazo:** función que se realiza frente a una pantalla y cuyo resultado es difícil de comprobar. Cambia más tarde y requiere más supervisión.
- **Plazo para el trabajo físico (de 4 a 6 años):** Gates habla de 4 años para el trabajo manual y admite que podrían ser 6.
- **Elección:** relaciones entre personas. Gates dice que los grupos elegirán dónde prescindir de la IA.
- INEMA interpreta esos plazos y propone las acciones. Las estimaciones son de Gates.

## Basado en

[The full Bill Gates interview: the AI risks no government is ready for](https://www.youtube.com/watch?v=AMhMZsPBm-g),
The Economist (The Insider), diciembre de 2026. En [LINHA.md](LINHA.md) (en portugués) figura el minuto de cada declaración incluida en el kit. Se dejaron fuera
deliberadamente los detalles sobre bioterrorismo y los temas personales y políticos que no te ayudan a prepararte.

## Licencia

MIT. Gratis en [inema.club](https://inema.club).