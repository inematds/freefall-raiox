"""Preparo antes do primeiro uso de um agente que vê a tela (FreeFall, Skydive ou qualquer outro).

Cada item vem com o porquê. `conferir(respostas)` diz o que falta: respostas é uma string de s/n na ordem dos itens.
"""

ITENS = [
    ("Rodei o raio-x no repositório e a nota foi 8 ou mais", "sem código para ler, você instala no escuro"),
    ("Baixei do repositório certo (walidboulanouar/freefall), não de um nome parecido",
     "existem projetos com o mesmo nome que são outra coisa ou só vitrine"),
    ("Instalei pelo DMG da página de versões, não pelo comando de uma linha (curl | sh)",
     "o comando de uma linha tira a quarentena do Mac sozinho; com o DMG é você quem decide"),
    ("Sei que o app não é assinado pela Apple e liberei eu mesmo em Ajustes > Privacidade e Segurança",
     "o Mac bloqueia na 1ª vez; nunca desligue o Gatekeeper do Mac inteiro"),
    ("Estou numa conta de teste do Mac, não na minha conta principal",
     "o agente vê tudo o que estiver aberto e pode clicar errado"),
    ("Fechei e-mail, banco, conversas e gerenciador de senhas", "a tela vai para o provedor de IA a cada passo"),
    ("Escolhi o provedor sabendo para onde vai a tela (python3 -m kit escolher)",
     "no padrão a tela vai para dois provedores"),
    ("Comecei em dry-run e li o que ele faria", "dry-run mostra o clique sem clicar"),
    ("Treinei o Esc duas vezes (em menos de 1 s)", "é o botão de parar tudo"),
    ("Deixei as confirmações LIGADAS", "desligadas, só fechar app e fechar janela continuam perguntando"),
    ("Deixei o modo drive DESLIGADO no começo", "no drive ele usa o seu mouse e teclado de verdade"),
    ("Não deixei o agente com tarefa de dinheiro, senha ou envio sem eu olhar",
     "o freio pergunta, mas um agente ainda pode clicar no lugar errado"),
]


def conferir(respostas):
    r = [c for c in respostas.lower() if c in "sn"]
    if len(r) != len(ITENS):
        raise ValueError(f"responda {len(ITENS)} itens com s ou n (recebi {len(r)})")
    faltam = [{"item": i + 1, "o_que": ITENS[i][0], "porque": ITENS[i][1]} for i, c in enumerate(r) if c == "n"]
    return {"feitos": len(ITENS) - len(faltam), "total": len(ITENS), "faltam": faltam, "pronto": not faltam}
