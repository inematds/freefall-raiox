# FreeFall Raio-X: INEMA’s free toolkit

[![FreeFall Raio-X: INEMA’s free toolkit](guia/assets/banner-en.jpg)](https://inematds.github.io/freefall-raiox/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

FreeFall is a free, open-source agent on GitHub that does on a Mac what OpenAI’s Skydive does. You speak, and it looks at your screen, clicks, and types. This kit answers the questions you might have before installing it. Does it actually work? Is it really free? Where does your screen data go? What safeguards does it have? The kit includes a **review of the FreeFall source code** ([ANALISE.md](ANALISE.md), in Portuguese), a **repository scanner** that scores any agent repository before you install it, a **tool to help you choose** the right setup, and a **readiness checklist**. All you need is Python 3. The kit does not install or run FreeFall.

## 📖 User guide

Full guide at **https://inematds.github.io/freefall-raiox/guia/en/**

🎬 Video: https://www.youtube.com/watch?v=G-icBU1EDMs

Build it from scratch with [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese).

## Prompt to paste into your AI assistant

```text
Read the repository at https://github.com/inematds/freefall-raiox (the README, ANALISE.md (in Portuguese), and the kit
folder). Explain in plain English what FreeFall does, what it actually costs, what data leaves my computer, and what
the risks are. Get my approval before installing anything. First, ask me what kind of computer I have (a Mac with an
M-series chip, an Intel Mac, Windows, or Linux), whether I want all screen data to stay on my computer, whether I have
ChatGPT Pro or Plus, and how much RAM I have. Download the kit into a folder of mine, run the tests, and show me that
they passed. Download the FreeFall source code into a separate folder and run "python3 -m kit raiox <pasta>". Explain
the score. Run "python3 -m kit escolher" with my answers, then run "python3 -m kit preparo". Once I approve, guide me
through installing FreeFall from the official DMG, one step at a time, using a test account on the Mac and starting
in dry-run mode.
```

## How to use it without installing and where to download it

- **Just want to understand how it works?** The [guide](https://inematds.github.io/freefall-raiox/guia/en/) and the [analysis](ANALISE.md) (in Portuguese) explain it all without requiring an installation.
- **Where can I find FreeFall?** The source code is at https://github.com/walidboulanouar/freefall, and the installer is on its Releases page. The DMG is for Macs with Apple silicon.
- **Where can I download the kit?** The kit is a folder of Python files with no installer, available at https://github.com/inematds/freefall-raiox

## How much it costs

The guide and the kit are free. For the AI to read and explain, you use the subscription you already have. FreeFall is also free, but its cloud AI charges per use: about US$0.0012 to US$0.0013 per task, as measured by the project itself (December 15, 2026). If you run the AI on your Mac, US$0.

- **🧠 AI:** Claude Code or Codex reads the review, runs the kit, and explains the score. This uses up your plan's limit.
- **⚙️ Software, no AI:** The X-ray, the chooser, the readiness checklist, and the tests run on your computer with Python 3, with no AI and no internet.
- **🔌 External service:** Only in FreeFall: cloud AI with a key charges per use. Through a ChatGPT plan, it uses the plan's quota. The kit doesn't call any API.

## What’s in the kit

This kit helps you find out how easy it is to review the code, what the AI costs, and who can see your screen before you install FreeFall. Here’s what you get:

**The main pieces**

- **[FreeFall code review (in Portuguese)](ANALISE.md)**: explains what we found in the version 0.3.0 code, including the modes, AI costs, where screenshots go, safeguards, and risks.
- **[Repository X-ray](kit/raiox.py)**: reviews a project folder without running any of its code and gives it a score from 0 to 10 based on how easy the repository is to review. the score doesn’t measure safety.
- **[Chooser](kit/escolher.py)**: helps you find the right option based on your system, plan, memory, and privacy preferences, and tells you what it costs and what data leaves your computer.
- **[Readiness checklist](kit/preparo.py)**: lists 12 things to check before you start, explains why each one matters, and shows what’s left based on your yes or no answers.

**What else is included**

- **[Mock project](exemplos/vitrine/)**: simulates a project with a promotional page and no code so you can see the X-ray give it a zero.
- **[Playbook with a ready-to-use prompt (in Portuguese)](PLAYBOOK.md)**: walks you through building a similar X-ray from scratch, with step-by-step instructions and a prompt for Claude Code or Codex.
- **[Kit tests](tests/)**: verify how the X-ray, chooser, and readiness checklist work with 38 automated checks.

## The process from start to finish (8 steps)

🧠 = you · ⚙️ = kit script (no AI or internet required) · 🤖 = your AI assistant

| # | Step | Command / what happens | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/freefall-raiox && cd freefall-raiox` | 🤖 |
| 2 | Test the kit | `python3 -m unittest discover -s tests -t .` → `Ran 38 tests … OK` | ⚙️ |
| 3 | Read the analysis | [ANALISE.md](ANALISE.md) (in Portuguese) covers modes, costs, what data leaves your computer, safeguards, and risks. | 🧠 |
| 4 | Download the FreeFall source code (without installing it) | `git clone --depth 50 https://github.com/walidboulanouar/freefall ../freefall` | 🤖 |
| 5 | Scan the repository | `python3 -m kit raiox ../freefall` → a score from 0 to 10 and findings to review | ⚙️ |
| 6 | Choose a setup | `python3 -m kit escolher --privado` (or `--chatgpt-pro`, `--chatgpt`, `--sistema windows`, `--ram 8`) | ⚙️ |
| 7 | Get your Mac ready | `python3 -m kit preparo`, then `python3 -m kit preparo ssssssssssss` with your answers | 🧠 + ⚙️ |
| 8 | Try it with safeguards in place | Use the official DMG, a test account, and dry-run mode. Press Esc twice to stop. | 🧠 |

---

## Technical setup

### Prerequisites

- Python 3.9 or later. The kit uses only the standard library. Tested with Python 3.12 on Linux on December 19, 2026. On Windows, replace `python3` with `py`.
- FreeFall requires a Mac with Apple silicon and macOS 14 or later. **We did not test FreeFall** because our machine runs Linux on ARM.

### What’s in the kit

| File | What it does |
|---|---|
| [ANALISE.md](ANALISE.md) (in Portuguese) | Reviews the FreeFall 0.3.0 source code and points to the file that supports each claim. |
| `kit/raiox.py` | Reads a repository folder without executing its contents and assigns a score from 0 to 10. It checks for actual source code, a license, tests, CI, SECURITY.md, safeguards in the code, where data goes (AI providers, the local computer, other addresses, and public IPs), telemetry, commands worth reviewing, and installer instructions that tell users to bypass system protections. |
| `kit/escolher.py` | Recommends a setup based on your answers. Options include FreeFall with AI running on your Mac, FreeFall with cloud AI, FreeFall through your ChatGPT plan, Skydive if you already have Pro, or waiting. It also shows the cost and what data leaves your computer. |
| `kit/preparo.py` | Explains the 12 checks to make before first use and shows what’s left based on your answers. |
| `exemplos/vitrine/` | A display-only repository you can scan to see what a score of zero looks like. |

### Commands

```bash
python3 -m kit raiox ../freefall              # exits 0 for a score of 8+, 1 below 8, or 2 if the folder does not exist
python3 -m kit raiox ../freefall --json       # outputs everything as JSON
python3 -m kit raiox exemplos/vitrine         # score of 0 because there is no source code
python3 -m kit escolher --privado --ram 16
python3 -m kit escolher --chatgpt-pro
python3 -m kit preparo
python3 -m kit preparo ssssnsssssss           # exits 1 and shows what is still missing
```

### Tests (38)

`python3 -m unittest discover -s tests -t .` covers display-only repositories (score of 0), complete repositories (score of 10),
the distinction between telemetry and a local log named “telemetry,” unusual addresses, public and private IP addresses,
test names, reporting dangerous commands with their locations, recognizing blocklists as safeguards while still reporting
addresses, reporting hazards inside a `safety` folder, ignoring comments, deducting points for installers that remove macOS
quarantine, detecting `curl | sh` in a README, handling missing folders, ignoring `node_modules`, recommending setups based
on OS, privacy preferences, subscription plan, and RAM, and checking the checklist and command-line interface.

### Scan limits

- **The score measures how easy the source code is to review.** It cannot determine whether the software is safe.
- **Packaged installers (DMG, EXE, MSI) are outside the scan’s scope.** Their contents may differ from the source code.
- **The scan runs offline** and only reads files in the repository.

## License

MIT. FreeFall is maintained by walidboulanouar/freefall and licensed under MIT. This kit is unaffiliated with FreeFall and OpenAI.

## Self-learning

When a test or a user catches a scanner error, write the rule on one line at the top of “Lessons” and add a test.

## Lessons

- A filename alone doesn’t prove what a file does. The scanner recognizes a blocklist by its filename and exempts its dangerous commands from reporting. It still reports any addresses in the file (December 19, 2026).
- “telemetry” in the code may refer to local logging. Telemetry sends usage data to an analytics service (December 19, 2026).