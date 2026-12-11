# Axiom Perps · SOL 15x · Grok Agents

Fully auto paper trading terminal that looks like Axiom’s Perpetuals tab.

- Live Hyperliquid SOL mid price feed
- Agents: Scout / Analyst / Risk / Executor
- 15x leverage, 8% equity sizing, hard 30% stop on margin
- Kill switch
- Paper only (no keys)

## Live on GitHub Pages
https://rocksolidnola.github.io/axiom-perp-bot

## Local run
```bash
npm install
npm start
```
Open http://localhost:3000

To go live later: swap paper fills for Hyperliquid Exchange SDK + agent wallet.