"""python3 -m kit <linha|acordar|chat-agente|negocio|pedido|markdown>"""
import argparse
import sys

from . import nucleo
from .dados import CHAT_AGENTE, PERFIS

SIM = {"s", "sim", "y", "yes", "1", "si", "sí"}


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m kit",
                                description="2·20 Início: os 2 anos de agitação e os 20 de transição, e como se preparar")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("linha", help="a linha do turmoil: os prazos de Gates, com o minuto da fala")
    a = sub.add_parser("acordar", help="o despertador: como avisar alguém sem só dar medo")
    a.add_argument("--perfil", choices=sorted(PERFIS), help="gera a conversa de 5 minutos pronta")
    c = sub.add_parser("chat-agente", help="5 perguntas: você está no chat ou no agente?")
    c.add_argument("--respostas", help=f"{len(CHAT_AGENTE)} letras s/n, ex.: ssnnn")
    n = sub.add_parser("negocio", help="mapa estratégico das funções do seu negócio")
    n.add_argument("csv", help="CSV: funcao,tipo,conferivel,lado (veja exemplo/negocio.csv)")
    sub.add_parser("pedido", help="o pedido para colar na sua IA")
    sub.add_parser("markdown", help="gera o LINHA.md")
    args = p.parse_args(argv)

    if args.cmd == "linha":
        print(nucleo.linha())
    elif args.cmd == "acordar":
        print(nucleo.acordar(args.perfil))
    elif args.cmd == "chat-agente":
        if args.respostas:
            r = args.respostas.strip().lower()
            if len(r) != len(CHAT_AGENTE) or set(r) - {"s", "n"}:
                print(f"--respostas precisa de {len(CHAT_AGENTE)} letras s ou n (ex.: ssnnn)", file=sys.stderr)
                return 2
            res = [x == "s" for x in r]
        else:
            res = [input(f"{q['pergunta']} (s/n) ").strip().lower() in SIM for q in CHAT_AGENTE]
        print(nucleo.relatorio_chat_agente(nucleo.avaliar_chat_agente(res)))
    elif args.cmd == "negocio":
        try:
            linhas = nucleo.ler_negocio(args.csv)
        except (OSError, ValueError) as e:
            print(f"erro: {e}", file=sys.stderr)
            return 2
        print(nucleo.relatorio_negocio(nucleo.mapa(linhas)))
    elif args.cmd == "pedido":
        print(nucleo.pedido())
    elif args.cmd == "markdown":
        print(nucleo.markdown(), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
