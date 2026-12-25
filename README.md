# FreeFall Raio-X: kit grátis do INEMA

[![FreeFall Raio-X: kit grátis do INEMA](guia/assets/banner.jpg)](https://inematds.github.io/freefall-raiox/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Apareceu no GitHub o FreeFall, um agente grátis e aberto que faz no Mac o que o Skydive da OpenAI faz: você fala, ele
olha a tela, clica e digita. Este kit responde às perguntas de antes de instalar: é de verdade? é grátis mesmo? para
onde vai a sua tela? quais freios ele tem? Para isso, traz a **análise do código do FreeFall** ([ANALISE.md](ANALISE.md)), um
**raio-x** que dá nota a qualquer repositório de agente antes de você instalar, um **escolhedor** do caminho certo para você e um
**checklist** de preparo. Só precisa de Python 3. O kit não instala nem roda o FreeFall.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/freefall-raiox/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=G-icBU1EDMs

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md)

## Pedido para colar na sua IA

```text
Leia o repositório https://github.com/inematds/freefall-raiox (o README, o ANALISE.md e a pasta kit). Me explique em
linguagem simples o que o FreeFall faz, quanto custa de verdade, o que sai do meu computador e os riscos. Não instale
nada antes do meu sim. Primeiro me pergunte: qual é o meu computador (Mac com chip M, Mac Intel, Windows ou Linux), se
eu quero que nada da tela saia do computador, se eu tenho ChatGPT Pro ou Plus e quanta memória eu tenho. Baixe o kit
numa pasta minha, rode os testes e me mostre que passaram. Baixe o código do FreeFall numa pasta separada e rode
"python3 -m kit raiox <pasta>"; me explique a nota. Rode "python3 -m kit escolher" com as minhas respostas e
"python3 -m kit preparo". Só depois, com o meu sim, me guie na instalação pelo DMG oficial, um passo por vez, numa conta
de teste do Mac, começando no modo dry-run.
```

## Usar sem instalar e onde baixar

- **Quer só entender?** O [guia](https://inematds.github.io/freefall-raiox/guia/) e a [análise](ANALISE.md) explicam tudo sem
  instalar nada.
- **Onde fica o FreeFall?** O código está em https://github.com/walidboulanouar/freefall e o instalador na página de versões
  dele (Releases). O DMG é para Mac com chip Apple Silicon.
- **Onde baixar o kit?** Não tem instalador: é uma pasta de arquivos Python em https://github.com/inematds/freefall-raiox

## Quanto custa

O guia e o kit são grátis. Para a IA ler e explicar, você usa a assinatura que já tem. O FreeFall também é grátis, mas a IA dele na nuvem cobra por uso: ~US$ 0,0012 a 0,0013 por tarefa, medição do próprio projeto (15/12/2026). Com a IA no seu Mac, US$ 0.

- **🧠 IA:** O Claude Code ou o Codex lê a análise, roda o kit e explica a nota. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O raio-x, o escolher, o preparo e os testes rodam no seu computador com Python 3, sem IA e sem internet.
- **🔌 Serviço externo:** Só no FreeFall: IA na nuvem com chave cobra por uso. Pelo plano ChatGPT, gasta a cota do plano. O kit não chama API.

## O que vem no kit

Este kit serve para você descobrir, antes de instalar o FreeFall, se dá para conferir o código, quanto custa a IA e quem vê a sua tela. Para isso, você recebe:

**As peças principais**

- **[Análise do FreeFall](ANALISE.md)**: explica o que lemos no código da versão 0.3.0: modos, custo da IA, destino da tela, freios e riscos.
- **[Raio-x do repositório](kit/raiox.py)**: lê a pasta de um projeto sem rodar nada dele e dá nota de 0 a 10: mede se dá para conferir, não se é seguro.
- **[Escolher o caminho](kit/escolher.py)**: aponta um caminho pelo seu sistema, plano, memória e privacidade, com o custo e o que sai do computador.
- **[Preparo antes do primeiro uso](kit/preparo.py)**: lista 12 cuidados, cada um com o porquê, e mostra o que falta pelas suas respostas de sim ou não.

**O que vem junto**

- **[Exemplo só de vitrine](exemplos/vitrine/)**: imita um projeto que só tem propaganda, sem código, para você ver o raio-x dar nota zero.
- **[Playbook com prompt pronto](PLAYBOOK.md)**: ensina a construir um raio-x parecido do zero, com os passos e um pedido para o Claude Code ou o Codex.
- **[Testes do kit](tests/)**: conferem as regras do raio-x, do escolher e do preparo com 38 checagens automáticas.

## O processo, do início ao fim (8 passos)

🧠 = você · ⚙️ = script do kit (sem IA, sem internet) · 🤖 = a IA trabalhando por você

| # | Passo | Comando / o que acontece | Quem |
|---|---|---|---|
| 1 | Baixar o kit | `git clone https://github.com/inematds/freefall-raiox && cd freefall-raiox` | 🤖 |
| 2 | Testar o kit | `python3 -m unittest discover -s tests -t .` → `Ran 38 tests … OK` | ⚙️ |
| 3 | Ler a análise | [ANALISE.md](ANALISE.md): modos, custo, o que sai do PC, freios, riscos | 🧠 |
| 4 | Baixar o código do FreeFall (sem instalar) | `git clone --depth 50 https://github.com/walidboulanouar/freefall ../freefall` | 🤖 |
| 5 | Raio-x | `python3 -m kit raiox ../freefall` → nota de 0 a 10 e os pontos para ler | ⚙️ |
| 6 | Escolher o caminho | `python3 -m kit escolher --privado` (ou `--chatgpt-pro`, `--chatgpt`, `--sistema windows`, `--ram 8`) | ⚙️ |
| 7 | Preparar o Mac | `python3 -m kit preparo`, depois `python3 -m kit preparo ssssssssssss` com as suas respostas | 🧠 + ⚙️ |
| 8 | Primeiro uso, com freio | DMG oficial, conta de teste, modo dry-run, Esc duas vezes para parar | 🧠 |

---

## Instalação técnica

### Pré-requisitos

- Python 3.9 ou mais novo, só a biblioteca padrão. Testado com 3.12 em Linux em 19/12/2026. No Windows, troque `python3` por `py`.
- Para o FreeFall (se decidir usar): Mac com chip Apple Silicon e macOS 14 ou mais novo. **Não testamos o FreeFall**, porque nossa
  máquina é Linux ARM.

### O que tem no kit

| Arquivo | O que faz |
|---|---|
| [ANALISE.md](ANALISE.md) | A análise do código do FreeFall 0.3.0, com o arquivo de cada afirmação. |
| `kit/raiox.py` | Lê uma pasta de repositório sem rodar nada e dá nota de 0 a 10: código de verdade, licença, testes, CI, SECURITY.md, freios no código, para onde manda dados (provedores de IA, o próprio PC, outros endereços e IPs públicos), telemetria, comandos para ler com calma e instalador que manda pular proteção do sistema. |
| `kit/escolher.py` | Diz o caminho certo: FreeFall com IA no seu Mac, FreeFall com IA na nuvem, FreeFall pelo seu plano ChatGPT, Skydive (se você já tem Pro) ou esperar. Mostra também o custo e o que sai do PC. |
| `kit/preparo.py` | Os 12 itens antes do primeiro uso, cada um com o porquê, e o que falta pelas suas respostas. |
| `exemplos/vitrine/` | Um repositório "só vitrine", para ver o raio-x dar zero. |

### Comandos

```bash
python3 -m kit raiox ../freefall              # sai 0 com nota 8+, 1 abaixo, 2 se a pasta não existe
python3 -m kit raiox ../freefall --json       # tudo em JSON
python3 -m kit raiox exemplos/vitrine         # nota 0: não tem código
python3 -m kit escolher --privado --ram 16
python3 -m kit escolher --chatgpt-pro
python3 -m kit preparo
python3 -m kit preparo ssssnsssssss           # sai 1 e mostra o que falta
```

### Testes (38)

`python3 -m unittest discover -s tests -t .` cobre: repositório só vitrine (nota 0), repositório completo (nota 10),
telemetria de verdade × log local com nome "telemetry", endereços estranhos, IP público × IP de casa, nomes de teste, comando
perigoso com o lugar, lista de bloqueio (que é freio) sem esconder endereço, pasta "safety" que não esconde perigo, comentário
que não conta, instalador que tira a quarentena do Mac (perde ponto), README com `curl | sh`, pasta inexistente, `node_modules`
ignorado, as escolhas por sistema, privacidade, plano e memória, o checklist e a linha de comando.

### O que o raio-x não faz

- **Não diz que é seguro:** a nota mede se dá para conferir o código.
- **Não abre o instalador pronto** (DMG, EXE, MSI), que pode ser diferente do código.
- **Não roda nada** do repositório analisado e não usa internet.

## Licença

MIT. O FreeFall é de walidboulanouar/freefall (MIT). Este kit não tem ligação com o FreeFall nem com a OpenAI.

## Self-learning

Quando um teste ou um usuário pegar um erro do raio-x, escreva a regra em uma linha no topo de "Lessons" e acrescente um teste.

## Lessons

- O nome de um arquivo não prova o que ele faz: a lista de bloqueio é reconhecida pelo nome do arquivo e só poupa os comandos
  perigosos, nunca os endereços (19/12/2026).
- "telemetry" no código pode ser só log local; telemetria é mandar uso para um serviço de análise (19/12/2026).
