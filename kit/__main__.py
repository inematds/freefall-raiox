"""Kit freefall-raiox — linha de comando (só biblioteca padrão; não roda nada do repositório analisado).

  python3 -m kit raiox <pasta-do-repositorio> [--json]     nota de 0 a 10: dá para conferir antes de instalar?
  python3 -m kit escolher [--sistema mac|mac-intel|windows|linux] [--privado] [--chatgpt-pro] [--chatgpt] [--ram 16] [--europa]
  python3 -m kit preparo                                    os 10 itens antes do primeiro uso
  python3 -m kit preparo ssnnsssssn                         o que falta, pelas suas respostas
"""
import argparse
import json
import sys

from .escolher import escolher
from .preparo import ITENS, conferir
from .raiox import analisar, texto


def _raiox(a):
    try:
        r = analisar(a.pasta)
    except ValueError as err:
        print(err, file=sys.stderr)
        return 2
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else texto(r))
    return 0 if r["nota"] >= 8 else 1


def _escolher(a):
    try:
        r = escolher(sistema=a.sistema, privado=a.privado, chatgpt_pro=a.chatgpt_pro, chatgpt=a.chatgpt,
                     ram_gb=a.ram, europa=a.europa)
    except ValueError as err:
        print(err, file=sys.stderr)
        return 2
    for k, rot in (("nome", "Use"), ("porque", "Por quê"), ("custo", "Custo"), ("sai_do_pc", "Sai do PC"),
                   ("precisa", "Precisa"), ("modo_inicial", "Comece em"), ("freio", "Freio"), ("dica", "Dica")):
        print(f"{rot}: {r[k]}")
    return 0


def _preparo(a):
    if not a.respostas:
        for i, (item, porque) in enumerate(ITENS, 1):
            print(f"{i:2}. {item}\n    por quê: {porque}")
        print("\nResponda com s/n na ordem: python3 -m kit preparo " + "s" * len(ITENS))
        return 0
    try:
        r = conferir(a.respostas)
    except ValueError as err:
        print(err, file=sys.stderr)
        return 2
    print(f"{r['feitos']} de {r['total']} feitos.")
    for f in r["faltam"]:
        print(f"  falta {f['item']}: {f['o_que']} ({f['porque']})")
    print("PRONTO para o primeiro teste" if r["pronto"] else "AINDA NÃO: resolva o que falta")
    return 0 if r["pronto"] else 1


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m kit", description="Kit freefall-raiox (INEMA)")
    s = p.add_subparsers(dest="cmd", required=True)
    r = s.add_parser("raiox", help="nota de um repositório antes de instalar")
    r.add_argument("pasta")
    r.add_argument("--json", action="store_true")
    e = s.add_parser("escolher", help="qual caminho usar")
    e.add_argument("--sistema", default="mac")
    e.add_argument("--privado", action="store_true", help="nada da tela pode sair do computador")
    e.add_argument("--chatgpt-pro", action="store_true", help="já tenho ChatGPT Pro")
    e.add_argument("--chatgpt", action="store_true", help="tenho ChatGPT (Plus) e o Codex")
    e.add_argument("--ram", type=int, default=16)
    e.add_argument("--europa", action="store_true", help="moro na Europa, Reino Unido ou Suíça")
    c = s.add_parser("preparo", help="checklist antes do primeiro uso")
    c.add_argument("respostas", nargs="?")
    a = p.parse_args(argv)
    return {"raiox": _raiox, "escolher": _escolher, "preparo": _preparo}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
