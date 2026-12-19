# Análise do FreeFall: o que tem dentro do "Skydive grátis"

Lemos o código do repositório [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) (licença MIT,
versão 0.3.0, commit `67d3757` de 18/12/2026) em 19/12/2026. **Só lemos: não instalamos nem rodamos o app.** Nossa
máquina é Linux ARM, e o app é para Mac. Cada afirmação abaixo aponta o arquivo do repositório onde ela está.

## Em uma frase

É um projeto de verdade, grande e cheio de testes, com freios que funcionam no próprio computador. Ele é grátis, mas a IA que
ele usa, não. Também não é assinado pela Apple, roda sem sandbox e, no padrão, manda a sua tela para dois provedores
de IA.

## O que ele é

- **Agente de voz e tela para Mac:** você fala, ele olha a tela, clica e digita. Pede macOS 14 ou mais novo e chip
  Apple Silicon. Mac Intel não roda (`README.md`).
- **Peças:** o "cérebro" em Python (`src/freefall`), o app de barra de menu em Swift (`app/`) e os clientes de Windows e Linux em Rust
  (`clients/`). Tudo conversa por um WebSocket local em `127.0.0.1:8765`. Cada lado prova ao outro, com um token, que é ele
  mesmo (`src/freefall/server/__init__.py`).
- **Windows e Linux:** só preview de linha de comando, sem o modo que usa o seu mouse. O próprio README diz "expect rough edges".

## Os 4 modos (nomes no código)

| Modo | O que faz | Padrão? |
|---|---|---|
| `dry-run` | Mostra o que faria e não clica em nada | padrão da linha de comando |
| `background` | Age dentro do app escolhido, e o seu ponteiro não mexe | padrão do app |
| `drive` | Usa o seu mouse e teclado de verdade | desligado até você ligar "Allow Drive mode" |
| `guide` | Só aponta e explica; o resto é recusado | — |

A imagem oficial fala em "três modos": o `guide` é o quarto, e está no código (`protocol/freefall-protocol.v1.json`).

## O app é grátis, a IA não

- **Provedores:** OpenAI, Anthropic, Google Gemini, OpenRouter, DeepSeek, Vercel AI Gateway, o seu plano ChatGPT
  (pelo Codex) e, no seu próprio computador, Ollama, LM Studio ou vLLM (`src/freefall/providers/`).
- **Padrão de fábrica:** IA na nuvem. Quem planeja é o Claude Haiku 5.5 (via OpenRouter) e quem confere o risco é o gpt-6-luna,
  da OpenAI (`src/freefall/config.py`). O caminho local só é escolhido sozinho se não houver chave nenhuma e já existir um
  modelo de visão no Ollama. O app sugere o `qwen3-vl:4b-instruct`, um download de 3,3 GB.
- **Custo medido pelo próprio projeto** (`BENCHMARKS.md`, 15/12/2026, 10 tarefas × 3 rodadas): cerca de US$ 0,0012
  a 0,0013 por tarefa, com 87% de acerto, tanto no gpt-6-luna quanto no Claude Haiku 5.5. O Gemini Flash Lite **apagou um
  arquivo sem perguntar** num pedido ambíguo. Os números são do projeto, não nossos. Ninguém de fora testou.

## O que sai do seu computador

| O quê | Para onde, no padrão | Dá para deixar no Mac? |
|---|---|---|
| A tela, a cada passo | o provedor que planeja **e** a OpenAI, que confere o risco | sim: só Ollama e nenhuma chave de nuvem |
| A voz (aperta para falar) | OpenAI (transcrição) | sim: reconhecimento da Apple no aparelho ou whisper local |
| A voz que responde | fica no Mac (voz do sistema) | já é local |
| Uso do app (telemetria) | não encontramos nenhum serviço de análise no código | — |
| Versão nova | só quando você manda procurar, ou uma checagem diária que vem desligada | — |

A chave da IA fica no **Chaveiro do Mac** (Keychain), nunca num arquivo de texto (`app/Sources/FreefallClient/KeychainWrite.swift`).

## Os freios (estão no código, não só no prompt)

1. **Lista fixa de recusa:** `rm -rf`, `sudo`, `curl … | sh`, formatar disco e um conjunto grande de comandos do Windows.
   Fica em `src/freefall/safety/gate.py`.
2. **Sempre pergunta** antes de ⌘Q, ⌘W, apagar com ⌘⌫ e enviar com ⌘↩.
3. **Nota de risco dada por uma IA** às outras ações. Passou de 0,6, ele pergunta.
4. **Botão com nome arriscado sempre pergunta:** enviar, apagar, pagar, comprar, senha, entrar, cancelar assinatura… São 11
   idiomas, português incluso (`src/freefall/decide/local.py`).
5. **A pergunta tem contagem regressiva** de 3 s por padrão (dá para mudar de 1 a 10). **Se o tempo acaba, a resposta é NÃO.**
6. **Esc duas vezes em menos de 1 s para tudo.** Mexer no mouse também pausa.
7. **Teto:** 6 passos por pedido (10 no modo drive), 120 s.
8. **Senha:** o campo de senha sai pintado de preto em cada quadro no app do Mac. No Chrome, o próprio projeto diz que é "melhor
   esforço", ainda não conferido num Mac real (`SECURITY.md`).

## Os riscos que achamos

- **Não é assinado nem notarizado pela Apple.** O Mac bloqueia na primeira vez e você libera à mão. O comando de instalação de uma
  linha (`curl … | sh`) **tira a quarentena do Mac sozinho** (`docs/install.sh`). Prefira o DMG.
- **Roda sem sandbox** e com permissão de Gravação de Tela, Acessibilidade e Microfone.
- **O freio de comandos é uma lista de bloqueio.** Ele pode digitar num Terminal, e uma lista sempre pode ser contornada. O
  histórico mostra várias correções contra comandos disfarçados.
- **As confirmações podem ser desligadas** nos Ajustes. Desligadas, só fechar app e fechar janela continuam perguntando.
- **O log local guarda o texto que ele digitou** (`runs/*.jsonl`), com permissão só para você.
- **O código é muito novo:** o histórico visível vai de 15 a 18/12/2026 e um só mantenedor revisa tudo (`CODEOWNERS`), embora 13 pessoas tenham commits.

## Os pontos fortes

- **Testes:** cerca de 2.000 em Python, 700 em Swift e 350 em Rust, que rodam sem internet.
- **CI em Mac, Linux e Windows:** CodeQL, Scorecard, busca de segredos (gitleaks) e dependências com versão travada.
- **Padrões prudentes:** dry-run na linha de comando, drive desligado, pergunta sem resposta = não, Esc duas vezes.
- **Sem telemetria remota** e com a chave no Chaveiro.

## Cuidado com o nome

Procurando "freefall" no GitHub em 19/12/2026, aparecem outros projetos:
- **Mesmo nome, outro produto:** `colonelpanic8/freefall` (MIT) é um cliente para usar o **Skydive da OpenAI** no Linux, no
  Windows e no Android. Ele precisa de login no ChatGPT, então não é uma cópia grátis.
- **Só vitrine:** há repositórios com README bonito, imagens e números de velocidade, mas **sem uma linha de código**. Rode
  `python3 -m kit raiox exemplos/vitrine` para ver como o raio-x dá nota zero a esse tipo.

## O que nosso raio-x deu (19/12/2026)

| Repositório | Nota | Por quê |
|---|---|---|
| walidboulanouar/freefall | 8 de 10 | código, licença, testes, CI, SECURITY.md, freios, sem telemetria; perde ponto pelo instalador que tira a quarentena e por 4 endereços sem explicação |
| colonelpanic8/freefall | 8 de 10 | código, testes, CI e freios; sem SECURITY.md |
| exemplo "só vitrine" (`exemplos/vitrine`) | 0 de 10 | não tem código |

A nota mede **se dá para conferir**, não se é seguro.

## Comparando com o Skydive (OpenAI)

O Skydive é o modo do app ChatGPT para Mac que faz a mesma coisa. Os fatos abaixo vêm de páginas sobre o lançamento, de 19/12/2026,
que repetem as estimativas da OpenAI:
- Lançado em 14/12/2026. Pede macOS 26. Só nos planos Pro (Pro 100, Pro 200, Pro 500) e Business Premium; fora do Free, Go e Plus.
- Gastando a cota inteira nele, são cerca de 5 h por semana no Pro 100, 10 h no Pro 200 e 25 h no Pro 500. Ele divide a cota com o Codex.
- O Pro ainda não abriu na Europa, no Reino Unido e na Suíça. Windows vem "em breve".

Nenhum dos dois foi testado por nós.
