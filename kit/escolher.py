"""Qual caminho usar: FreeFall com IA no seu Mac, FreeFall com IA na nuvem, Skydive pelo plano, ou esperar.

Regras tiradas do código do FreeFall 0.3.0 (lido em 19/12/2026) e das páginas do Skydive na mesma data.
Nada aqui foi medido por nós: os custos por tarefa são os do próprio projeto FreeFall (BENCHMARKS.md, 15/12/2026).
"""

SISTEMAS = ("mac", "mac-intel", "windows", "linux")


def escolher(sistema="mac", privado=False, chatgpt_pro=False, chatgpt=False, ram_gb=16, europa=False):
    if sistema not in SISTEMAS:
        raise ValueError(f"sistema deve ser um de: {', '.join(SISTEMAS)}")
    if ram_gb < 1:
        raise ValueError("ram em GB deve ser 1 ou mais")
    base = {"modo_inicial": "dry-run (só mostra o que faria) → background (age dentro de um app) → drive por último",
            "freio": "Esc duas vezes para tudo; pergunta sem resposta em 3 s vale NÃO"}
    if sistema == "mac-intel":
        return dict(base, nome="Esperar (o FreeFall não roda em Mac Intel)",
                    porque="O FreeFall pede macOS 14+ com chip Apple Silicon; o instalador é só arm64. O Skydive pede macOS 26.",
                    custo="—", sai_do_pc="nada", precisa="um Mac com chip M1 ou mais novo",
                    dica="Para Windows/Linux/Intel, veja agentes que rodam nesses sistemas (ex.: o kit opensky-local do INEMA).")
    if sistema in ("windows", "linux"):
        return dict(base, nome="Esperar, ou só testar o preview em dry-run/guide",
                    porque=f"No {sistema.capitalize()} o FreeFall é preview de linha de comando: recusa o modo drive e o "
                           "instalador não é assinado. O Skydive também é só Mac (Windows 'em breve').",
                    custo="o do provedor de IA, se testar", sai_do_pc="a tela, para o provedor que você escolher",
                    precisa="Python 3.11+ e paciência com arestas (palavras do próprio projeto)",
                    dica="Se for testar, use --private <APP> para mostrar só um app e comece em dry-run.")
    if chatgpt_pro and not europa:
        return dict(base, nome="Skydive (já está no seu plano Pro)",
                    porque="Você já paga o Pro: o Skydive vem junto (~5 h/semana no Pro 100, ~25 h no Pro 500, "
                           "estimativa da OpenAI gastando toda a cota nele). Precisa de macOS 26.",
                    custo="o plano que você já tem (divide a cota com o Codex)",
                    sai_do_pc="a tela e a voz, para a OpenAI",
                    precisa="macOS 26+ e o app do ChatGPT",
                    dica="Quer comparar? O FreeFall também usa o seu plano ChatGPT pelo Codex (provedor chatgpt).")
    if privado:
        aviso = "" if ram_gb >= 16 else f" Com {ram_gb} GB de memória o modelo local pode ficar lento ou não caber."
        return dict(base, nome="FreeFall + IA no seu Mac (Ollama)",
                    porque="É o único jeito de custo zero e sem a tela sair do Mac: modelo de visão no Ollama "
                           "(o app sugere qwen3-vl:4b-instruct, download de 3,3 GB) e voz no próprio Mac." + aviso,
                    custo="US$ 0 (a luz do seu computador)",
                    sai_do_pc="nada da tela nem da voz, SE o Mac não tiver nenhuma chave de nuvem (com chave da OpenAI, a "
                              "tela vai para ela conferir o risco) e a voz estiver local (Apple on-device ou whisper)",
                    precisa="Mac Apple Silicon, macOS 14+, Ollama, ~4 GB livres",
                    dica="Modelo local pode ser mais fraco: comece em dry-run e confira o que ele faria antes de soltar.")
    if chatgpt:
        return dict(base, nome="FreeFall usando o seu plano ChatGPT (via Codex)",
                    porque="O FreeFall tem o provedor chatgpt: roda o Codex que você já tem logado, travado "
                           "(sem terminal, sem busca, só os comandos do FreeFall). Não precisa de chave de API.",
                    custo="a cota do seu plano ChatGPT",
                    sai_do_pc="a tela, para a OpenAI (pelo Codex)",
                    precisa="Codex CLI logado na sua conta ChatGPT",
                    dica="O plano Plus não tem Skydive; assim você testa o mesmo tipo de agente sem trocar de plano.")
    return dict(base, nome="FreeFall + IA na nuvem com chave (OpenRouter ou OpenAI)",
                porque="É o padrão de fábrica: planeja com Claude Haiku 5.5 (OpenRouter) ou gpt-6-luna (OpenAI) "
                       "e confere o risco com a OpenAI.",
                custo="por uso: ~US$ 0,0012 a 0,0013 por tarefa na medição do próprio projeto (15/12/2026)",
                sai_do_pc="a tela vai para DOIS provedores (o que planeja e a OpenAI, que confere o risco) e a voz "
                          "vai para a OpenAI (transcrição)",
                precisa="Mac Apple Silicon, macOS 14+, uma chave de API (fica no Chaveiro do Mac)",
                dica="Feche e-mail, banco e conversas antes; use o modo Private para mostrar só um app.")
