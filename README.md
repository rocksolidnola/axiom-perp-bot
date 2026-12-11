# Axiom Perps · SOL 15x · Grok Agents

Fully auto paper + live-ready trading terminal for Solana perpetuals on Hyperliquid (Axiom frontend).

## Frontend (Axiom-style UI)
https://htmlpreview.github.io/?https://github.com/rocksolidnola/axiom-perp-bot/blob/main/index.html

## Live Backend (Python SDK)
```bash
pip install hyperliquid-python-sdk eth-account
export HL_AGENT_KEY="0x..."          # agent private key (cannot withdraw)
export HL_MASTER_ADDRESS="0x..."     # your main wallet address
export LIVE=1                        # omit for paper
python live_bot.py
```

### Agent Wallet Setup
1. On Hyperliquid → More → API → create agent wallet
2. Approve it with your main wallet
3. Use the agent private key + your main address above

Hard rules: 15x, 8% equity size, 30% stop, kill switch in UI.
