import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout

from kit import nucleo
from kit.__main__ import main
from kit.dados import CHAT_AGENTE, DIFICIL_ACORDAR, LINHA, PERFIS

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXEMPLO = os.path.join(RAIZ, "exemplo", "negocio.csv")


def rodar(*args):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = main(list(args))
    return code, buf.getvalue()


class TestLinha(unittest.TestCase):
    def test_todo_item_tem_fala_e_minuto(self):
        for i in LINHA:
            self.assertTrue(i["fala"] and i["min"] and i["quem"] == "Gates", i)

    def test_tem_os_prazos_do_pdf(self):
        prazos = [i["prazo"] for i in LINHA]
        for p in ["já", "2 anos", "4 anos", "5 anos", "5 a 6 anos", "6 anos", "menos de 20 anos"]:
            self.assertIn(p, prazos)

    def test_leitura_separada_de_gates(self):
        txt = nucleo.linha()
        self.assertIn("Leitura do INEMA", txt)
        self.assertIn("não de Gates", txt)
        self.assertIn("estimativas", txt)

    def test_markdown_tem_fonte_e_todas_as_linhas(self):
        md = nucleo.markdown()
        self.assertIn("AMhMZsPBm-g", md)
        self.assertEqual(md.count("\n| "), len(LINHA) + 1)

    def test_linha_md_em_dia(self):
        with open(os.path.join(RAIZ, "LINHA.md"), encoding="utf-8") as f:
            self.assertEqual(f.read(), nucleo.markdown())


class TestAcordar(unittest.TestCase):
    def test_tres_erros_e_tres_passos(self):
        txt = nucleo.acordar()
        for n in ["1.", "2.", "3."]:
            self.assertIn(n, txt)
        self.assertIn("despertador", txt)

    def test_abre_com_gates_dizendo_que_e_dificil(self):
        txt = nucleo.acordar()
        self.assertTrue(txt.startswith("Eu falo disso há anos"))
        self.assertIn(DIFICIL_ACORDAR[0]["fala"], txt)

    def test_conversa_para_cada_perfil(self):
        for p in PERFIS:
            txt = nucleo.conversa(p)
            self.assertIn("Esta semana", txt)
            self.assertIn("The Economist", txt)

    def test_perfil_invalido(self):
        with self.assertRaises(ValueError):
            nucleo.conversa("chefe")

    def test_cli_perfil(self):
        code, out = rodar("acordar", "--perfil", "familia")
        self.assertEqual(code, 0)
        self.assertIn("Conversa de 5 minutos", out)


class TestChatAgente(unittest.TestCase):
    def test_tudo_nao_dormindo(self):
        av = nucleo.avaliar_chat_agente([False] * len(CHAT_AGENTE))
        self.assertEqual(av["estagio"], "dormindo")
        self.assertEqual(len(av["falta"]), len(CHAT_AGENTE))

    def test_um_sim_no_chat(self):
        self.assertEqual(nucleo.avaliar_chat_agente([True] + [False] * 4)["estagio"], "no chat")

    def test_tres_no_meio(self):
        self.assertEqual(nucleo.avaliar_chat_agente([True] * 3 + [False] * 2)["estagio"], "no meio do caminho")

    def test_tudo_sim_no_agente(self):
        av = nucleo.avaliar_chat_agente([True] * len(CHAT_AGENTE))
        self.assertEqual(av["estagio"], "no agente")
        self.assertEqual(av["falta"], [])

    def test_tamanho_errado(self):
        with self.assertRaises(ValueError):
            nucleo.avaliar_chat_agente([True])

    def test_cli_respostas(self):
        code, out = rodar("chat-agente", "--respostas", "ssnnn")
        self.assertEqual(code, 0)
        self.assertIn("Próximo passo", out)
        self.assertIn("roadmap2027", out)

    def test_cli_respostas_invalidas(self):
        import contextlib
        with contextlib.redirect_stderr(io.StringIO()):
            code, _ = rodar("chat-agente", "--respostas", "sx")
        self.assertEqual(code, 2)


class TestNegocio(unittest.TestCase):
    def test_exemplo(self):
        m = nucleo.mapa(nucleo.ler_negocio(EXEMPLO))
        self.assertEqual(len(m), 6)
        self.assertEqual(m[0]["janela"], "primeira janela")
        self.assertEqual(m[-1]["janela"], "escolha")

    def test_conferivel_de_tela_e_primeira_janela(self):
        m = nucleo.mapa([{"funcao": "x", "tipo": "tela", "conferivel": True, "lado": "custo"}])
        self.assertEqual(m[0]["quando"], "2 a 4 anos")

    def test_fisico_4_a_6(self):
        m = nucleo.mapa([{"funcao": "x", "tipo": "fisico", "conferivel": False, "lado": "custo"}])
        self.assertEqual(m[0]["quando"], "4 a 6 anos")

    def test_receita_tem_pergunta_do_cliente(self):
        m = nucleo.mapa([{"funcao": "x", "tipo": "tela", "conferivel": False, "lado": "receita"}])
        self.assertIn("cliente", m[0]["pergunta"])

    def test_tipo_invalido(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8") as f:
            f.write("funcao,tipo,conferivel,lado\nX,robo,s,custo\n")
        try:
            with self.assertRaises(ValueError):
                nucleo.ler_negocio(f.name)
        finally:
            os.unlink(f.name)

    def test_relatorio_tem_5_perguntas(self):
        rel = nucleo.relatorio_negocio(nucleo.mapa(nucleo.ler_negocio(EXEMPLO)))
        for t in ["Valor", "Equipe", "Continuidade", "Dependência", "Tempo"]:
            self.assertIn(f"**{t}:**", rel)

    def test_cli_negocio(self):
        code, out = rodar("negocio", EXEMPLO)
        self.assertEqual(code, 0)
        self.assertIn("Mapa estratégico", out)

    def test_cli_arquivo_inexistente(self):
        import contextlib
        with contextlib.redirect_stderr(io.StringIO()):
            code, _ = rodar("negocio", "/nao/existe.csv")
        self.assertEqual(code, 2)


class TestPedido(unittest.TestCase):
    def test_pedido_nao_inventa(self):
        txt = nucleo.pedido()
        self.assertIn("Não invente", txt)
        self.assertIn("7 dias", txt)


if __name__ == "__main__":
    unittest.main()
