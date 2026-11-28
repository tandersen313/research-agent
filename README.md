# Interview Research Agent

A small AI agent that runs on a Raspberry Pi 5. You give it a company name and a role. It searches the web and writes a one-page interview brief covering what the company does, its main products, recent news, competitors and likely interview questions.

Built by Tom Andersen as a hands-on project in building with the Claude API.

## How it works

1. You enter a company name and a role.
2. The script sends a prompt to Claude (claude-sonnet-5-5) and gives it a web search tool.
3. Claude decides what to search and when, then writes the brief.
4. The brief is printed to the screen and saved as a Markdown file.

## Guardrails

- **Read-only:** the agent's only tool is web search. It can't change files, send messages or run commands.
- **Search cap:** limited to 5 web searches per run.
- **Output cap:** max_tokens limits how long the answer can be.
- **Spend limit:** the API account is prepaid, with auto-reload off and a monthly workspace spending limit.
- **Sandbox:** runs on a separate Raspberry Pi, away from my main computer.
- **No secrets in code:** the API key is stored in an environment variable, never in this repo.

## Setup

```
git clone https://github.com/tandersen313/research-agent.git
cd research-agent
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-key-here"
```

## Usage

```
python3 agent.py
```

Then enter a company name and a role, for example "Chainguard" and "Customer Success Manager".

## Running it from my Mac

I set up two shortcuts on my MacBook so I never have to log in to the Pi by hand. An SSH key handles login, so there's no password prompt.

Add these to `~/.zshrc` on the Mac, using your own username and hostname:

```
alias brief="ssh -t tom@piagent.local 'bash -ic \"cd ~/research-agent && venv/bin/python agent.py\"'"
alias getbriefs="scp 'tom@piagent.local:research-agent/*-brief.md' ~/briefs/"
```

- `brief` connects to the Pi over SSH and starts the agent. `-t` lets you answer the prompts, and `bash -ic` loads the API key from the Pi's environment.
- `getbriefs` copies every saved brief from the Pi into `~/briefs` on the Mac.

## Limitations

The brief is a first draft. Facts from web searches can differ between runs, so check key details before relying on them.

## Ideas for next steps

- Let it ask follow-up questions
- Add a step-by-step tool loop that I control in code
- Compare briefs across companies in my job search
