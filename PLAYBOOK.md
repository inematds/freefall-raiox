# PLAYBOOK — freefall-raiox, da pasta vazia ao kit funcionando

Para quem quer construir um raio-x de repositório parecido (para qualquer agente que vê a tela), só com Python 3.

## 1. A árvore

```
freefall-raiox/
├── kit/
│   ├── __init__.py
│   ├── __main__.py      # linha de comando: raiox | escolher | preparo
│   ├── raiox.py         # lê a pasta, junta os sinais, dá a nota
│   ├── escolher.py      # regras do caminho certo (sistema, privacidade, plano, memória)
│   └── preparo.py       # checklist de 12 itens
├── tests/
│   ├── test_raiox.py            # repositórios falsos criados em pasta temporária
│   └── test_escolher_preparo.py
├── exemplos/vitrine/README.md   # repositório "só vitrine" para ver o zero
├── ANALISE.md                   # leitura humana do código do FreeFall
└── README.md / README.en.md / README.es.md
```

## 2. Os passos

| # | O que construir | Como saber que deu certo |
|---|---|---|
| 1 | `raiox.analisar(pasta)`: andar pela pasta com `os.walk`, pulando `.git`, `node_modules`, `vendor`, `dist`, `build`, `target`, `.venv` e arquivos maiores que 1 MB | roda em menos de 2 s num repositório de 700 arquivos |
| 2 | Separar código, testes (`tests/`, `test_*`, `*_test.*`, `*.spec.*`), CI (`.github/workflows`), licença e `SECURITY.md` | contagens batem com `find` |
| 3 | Endereços: tirar `http(s)://` e `ws(s)://` do código e classificar em provedor de IA, o próprio PC, IP de casa (ignorado), IP público e outros | um IP público plantado aparece na lista |
| 4 | Telemetria: procurar o SDK ou o endereço do serviço (sentry, posthog, mixpanel…), **nunca a palavra "telemetry"** | o log local chamado `Telemetry` não conta |
| 5 | Comandos para ler: `shell=True`, `os.system`, `eval/exec`, AppleScript, `curl | sh`, PowerShell com base64. Comentário não conta; arquivo cujo **nome** é `deny*`/`block*` é lista de recusa | o teste com `src/safety/unsafe_run.py` ainda acusa |
| 6 | Proteção pulada: em README **e** em scripts `.sh/.ps1`, achar `xattr -d com.apple.quarantine`, `spctl --master-disable`, `Set-ExecutionPolicy Bypass`, `curl | sh` | o instalador que tira a quarentena perde 1 ponto |
| 7 | Nota: código 2, licença 1, testes 2, CI 1, SECURITY 1, freio 1, endereços explicados 1, sem telemetria 1, menos 1 por proteção pulada; sem código = 0 | repositório completo 10, vitrine 0 |
| 8 | `escolher` e `preparo`: regras simples com o porquê em cada saída | 38 testes OK |

## 3. Prompt para fazer com Claude Code ou Codex

```text
Crie um pacote Python "kit" só com a biblioteca padrão. raiox.analisar(pasta) lê um repositório sem executar nada
e devolve nota de 0 a 10 com os sinais: arquivos de código, licença (MIT/Apache/GPL/BSD/MPL), testes, CI, SECURITY.md,
freios (dry-run, confirm, approval, kill switch), endereços de rede do código classificados (provedores de IA conhecidos,
localhost, IP privado ignorado, IP público e outros a conferir), telemetria só por SDK/endereço de serviço de análise,
comandos perigosos com arquivo:linha (comentário não conta; arquivo com nome deny*/block* é lista de recusa) e instruções
que pulam proteção do sistema em README ou em script de instalação (perde 1 ponto). Sem código = nota 0.
Escreva os testes com repositórios falsos em pasta temporária, cobrindo cada regra e cada armadilha acima.
```

## 4. Testes

```bash
python3 -m unittest discover -s tests -t .     # Ran 38 tests … OK
python3 -m kit raiox exemplos/vitrine           # Nota: 0 de 10
```

## 5. Rodar de tempos em tempos (opcional)

Para reavaliar o repositório a cada versão nova:

```bash
# crontab -e  →  toda segunda, 9h
0 9 * * 1 cd ~/freefall && git pull -q && cd ~/freefall-raiox && python3 -m kit raiox ../freefall > ~/raiox-freefall.txt
```

```mermaid
flowchart LR
  A[pasta do repositório] --> B[os.walk sem rodar nada]
  B --> C[código / testes / CI / licença]
  B --> D[endereços e telemetria]
  B --> E[comandos e proteção pulada]
  C & D & E --> F[nota 0 a 10 + pontos para ler]
```
