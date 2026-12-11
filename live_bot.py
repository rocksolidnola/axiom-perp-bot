#!/usr/bin/env python3
"""
Axiom-style SOL 15x Grok Agents — Live Trading Backend
Uses official Hyperliquid Python SDK + agent wallet.
PAPER mode by default. Set LIVE=1 and env vars for real orders.
"""

import os
import time
import random
from eth_account import Account
from hyperliquid.info import Info
from hyperliquid.exchange import Exchange
from hyperliquid.utils import constants

# Config
AGENT_KEY = os.environ.get("HL_AGENT_KEY")          # agent private key (0x...)
MASTER_ADDRESS = os.environ.get("HL_MASTER_ADDRESS")  # your main wallet address
LIVE = os.environ.get("LIVE", "0") == "1"
LEVERAGE = 15
SIZE_PCT = 0.08  # 8% of equity
STOP_PCT = 30

info = Info(constants.MAINNET_API_URL, skip_ws=True)
exchange = None

if LIVE and AGENT_KEY and MASTER_ADDRESS:
    agent = Account.from_key(AGENT_KEY)
    exchange = Exchange(agent, constants.MAINNET_API_URL, account_address=MASTER_ADDRESS)
    print(f"LIVE mode — agent {agent.address} trading for {MASTER_ADDRESS}")
else:
    print("PAPER mode (set LIVE=1 + HL_AGENT_KEY + HL_MASTER_ADDRESS for real orders)")

def get_sol_price():
    mids = info.all_mids()
    return float(mids.get("SOL", 0))

def place_order(side, size, price):
    if not LIVE or not exchange:
        print(f"[PAPER] {side.upper()} {size:.4f} SOL @ {price:.2f}")
        return {"status": "ok", "paper": True}
    is_buy = side == "long"
    # Market-like via tight limit IOC
    limit_px = price * (1.001 if is_buy else 0.999)
    try:
        result = exchange.order(
            "SOL",
            is_buy,
            size,
            limit_px,
            {"limit": {"tif": "Ioc"}},
            reduce_only=False
        )
        print(f"[LIVE] order result: {result}")
        return result
    except Exception as e:
        print(f"[LIVE] order error: {e}")
        return {"status": "error", "error": str(e)}

def main():
    print("Axiom SOL 15x Agents online")
    equity = 1000.0  # paper equity; replace with real user_state in live
    position = None
    while True:
        try:
            price = get_sol_price()
            if not price:
                time.sleep(4)
                continue
            print(f"SOL ${price:.2f} | Equity ${equity:.0f} | Mode {'LIVE' if LIVE else 'PAPER'}")

            if not position and random.random() > 0.92:
                side = "long" if random.random() > 0.5 else "short"
                notional = equity * SIZE_PCT * LEVERAGE
                size = notional / price
                print(f"Signal {side} size {size:.4f}")
                res = place_order(side, size, price)
                if res.get("status") == "ok":
                    position = {"side": side, "size": size, "entry": price, "lev": LEVERAGE}
                    print(f"Opened {side}")

            if position:
                # simple risk check
                pnl = (price - position["entry"]) * position["size"] if position["side"] == "long" else (position["entry"] - price) * position["size"]
                pnl_pct = (pnl / (position["entry"] * position["size"] / LEVERAGE)) * 100
                if pnl_pct < -STOP_PCT:
                    print(f"STOP hit {pnl_pct:.1f}% — closing")
                    place_order("short" if position["side"] == "long" else "long", position["size"], price)
                    position = None
                    equity += pnl

            time.sleep(4)
        except KeyboardInterrupt:
            print("Stopped")
            break
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(4)

if __name__ == "__main__":
    main()
