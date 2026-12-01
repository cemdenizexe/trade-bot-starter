# Trade Bot Starter

A curated, hand-checked starting point for people who want to **build their own trading bot**: open-source frameworks, AI agent desks, backtesting and quant libraries, data sources, a 7-day learning path, and the validation habits that separate a real edge from a lucky backtest.

🇹🇷 [Türkçe sürüm](README.tr.md)

> **Not financial advice.** Everything here is for learning and building. Most strategies lose money once fees, slippage and overfitting are accounted for. Paper-trade first, then risk only what you can afford to lose.

**How this list was checked (2026-12-02):** every GitHub repo below was confirmed to exist, and its license and last commit date were read from the repo itself. "Last commit" is the date of the latest commit on the default branch at that time.

---

## Contents

- [Algo trading vs quant trading](#algo-trading-vs-quant-trading)
- [Suggested path](#suggested-path)
- [Learning: 7-day starter plan](#learning-7-day-starter-plan)
- [Bot frameworks and execution engines](#bot-frameworks-and-execution-engines)
- [Backtesting](#backtesting)
- [AI agents and trading desks](#ai-agents-and-trading-desks)
- [Machine learning, RL and forecasting](#machine-learning-rl-and-forecasting)
- [Quant research and statistics](#quant-research-and-statistics)
- [Exchange connectivity and data libraries](#exchange-connectivity-and-data-libraries)
- [Dashboards and terminals](#dashboards-and-terminals)
- [Market data websites](#market-data-websites)
- [Papers and curated lists](#papers-and-curated-lists)
- [Validation checklist](#validation-checklist)
- [Red flags in social media trading content](#red-flags-in-social-media-trading-content)
- [Project ideas](#project-ideas)
- [License notes](#license-notes)
- [Contributing](#contributing)

---

## Algo trading vs quant trading

Most resources fall into one of two jobs:

| | **Algo trading** | **Quant trading** |
|---|---|---|
| Question it answers | "Does the bot execute the rule reliably?" | "Does the rule actually make money, or was it luck?" |
| Nature of the work | Engineering | Statistics and research |
| Typical tasks | Exchange connection, order management, scheduling, monitoring, agent orchestration | Hypothesis, backtest, overfitting control, uncertainty, risk |
| Failure mode | Bot crashes, double orders, missed fills | Strategy looks great in backtest, loses live |

**Data** feeds both. A bot needs both halves: perfect execution of a rule with no edge still loses money, and a real edge with broken execution never gets captured.

## Suggested path

1. **Learn the basics.** Use the 7-day plan below.
2. **Pick your market.** Crypto (24/7, easy API access), US stocks (broker needed) or prediction markets.
3. **Get data.** Use free sources first (see [Market data websites](#market-data-websites)).
4. **Research and backtest** with a fast tool (e.g. vectorbt).
5. **Validate properly.** Run the [validation checklist](#validation-checklist). This is where most strategies die, and that is a good thing.
6. **Paper-trade** on a testnet or paper account, with the same code you will run live.
7. **Go live small**, with hard limits on position size and total loss.

---

## Learning: 7-day starter plan

| Day | Resource | What you get |
|---|---|---|
| 1 | [Quantra: Quantitative Finance & Trading Strategies (YouTube playlist)](https://www.youtube.com/watch?v=7Ga8pSlsr8A&list=PLvoal9WEcFgIJXRLQrszAnSXDdiC5Sh9W) | What quantitative trading is |
| 2–3 | [freeCodeCamp: Algorithmic Trading Using Python, full course](https://www.youtube.com/watch?v=xfzGZB4HhEE) ([article](https://www.freecodecamp.org/news/algorithmic-trading-using-python-course/), [code](https://github.com/nickmccullum/algorithmic-trading-python)) | An equal-weight S&P 500 fund, a momentum strategy and a value screener in Python |
| 4 | [Quantra: Introduction to Machine Learning for Trading (free course)](https://quantra.quantinsti.com/course/introduction-to-machine-learning-for-trading) | Supervised ML models applied to market data |
| 5–6 | Your own project | Pick a stock universe, build a momentum strategy, backtest it, then run the [validation checklist](#validation-checklist) |
| 7 | [Jane Street Real-Time Market Data Forecasting (Kaggle)](https://www.kaggle.com/competitions/jane-street-real-time-market-data-forecasting) | Real (anonymized) production market data and the top solution write-ups |

> ⚠️ The freeCodeCamp course uses the **IEX Cloud** API, which was shut down on 31 Aug 2024. Swap in another data source (e.g. yfinance for prototyping, or your broker's API) when you follow along.

---

## Bot frameworks and execution engines

| Project | What it does | License | Last commit |
|---|---|---|---|
| [freqtrade/freqtrade](https://github.com/freqtrade/freqtrade) | Crypto bot: strategy development, backtesting, hyperparameter optimization, live trading and Telegram control. Includes **FreqAI**, a module for adaptive ML models that retrain periodically. | GPL-3.0 | 2026-11-30 |
| [hummingbot/hummingbot](https://github.com/hummingbot/hummingbot) | Market making and arbitrage across many centralized and decentralized exchanges | Apache-2.0 | 2026-11-18 |
| [nautechsystems/nautilus_trader](https://github.com/nautechsystems/nautilus_trader) | Event-driven platform with a Rust core and Python strategies. **The same strategy code runs in backtest and live**, which removes a whole class of backtest-vs-live bugs. | LGPL-3.0 | 2026-12-01 |
| [QuantConnect/Lean](https://github.com/QuantConnect/Lean) | QuantConnect's open-source engine (C#); strategies in Python or C#; stocks, options, futures, crypto | Apache-2.0 | 2026-12-01 |
| [jesse-ai/jesse](https://github.com/jesse-ai/jesse) | Python framework for researching and backtesting crypto strategies, with a simple syntax | MIT | 2026-11-30 |
| [Lumiwealth/lumibot](https://github.com/Lumiwealth/lumibot) | Write, backtest and deploy strategies; stock-friendly; broker integrations including Alpaca (see its docs for the full list) | GPL-3.0 | 2026-12-01 |
| [Drakkar-Software/OctoBot](https://github.com/Drakkar-Software/OctoBot) | Crypto bot with a web UI and ready-made strategies | GPL-3.0 | 2026-11-19 |
| [alexanderwanyoike/the0](https://github.com/alexanderwanyoike/the0) | Self-hosted trading engine (Docker/Kubernetes); bots run as containers; ships an MCP server so AI coding agents can deploy and debug bots | Apache-2.0 | 2026-11-30 |
| [asavinov/intelligent-trading-bot](https://github.com/asavinov/intelligent-trading-bot) | Generates ML-based trading signals and sends them to Telegram | MIT | 2026-11-29 |
| [rodlaf/KalshiMarketMaker](https://github.com/rodlaf/KalshiMarketMaker) | Market-making bot for Kalshi prediction markets with explicit safety controls and operational tooling | MIT | 2026-04-14 |

## Backtesting

| Project | What it does | License | Last commit |
|---|---|---|---|
| [polakowo/vectorbt](https://github.com/polakowo/vectorbt) | Vectorized backtesting with NumPy/Numba: sweep thousands of parameter combinations in seconds | Apache-2.0 + Commons Clause | 2026-11-28 |
| [nkaz001/hftbacktest](https://github.com/nkaz001/hftbacktest) | Tick-level backtesting for high-frequency strategies that models queue position and latency; Rust core with Python bindings | MIT | 2025-12-23 |
| [mementum/backtrader](https://github.com/mementum/backtrader) | Classic event-driven Python backtester. ⚠️ **Effectively unmaintained** (last commit 2023-04-19). Still good for learning. | GPL-3.0 | 2023-04-19 |

> **Typical workflow:** screen many ideas quickly with a vectorized tool (vectorbt), then re-test the survivors in an event-driven engine (Nautilus, LEAN) that simulates execution realistically.

## AI agents and trading desks

| Project | What it does | License | Last commit |
|---|---|---|---|
| [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) | Multi-agent LLM framework that simulates a trading firm: analysts, bull/bear researchers, trader and risk manager | Apache-2.0 | 2026-11-25 |
| [HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) | A personal trading agent: research, backtests and data tools (including SEC filings) | MIT | 2026-12-01 |
| [galleonlabs/hypergrok-trading-desk](https://github.com/galleonlabs/hypergrok-trading-desk) | A 7-role Hyperliquid trading desk for AI agents; **only one role can place orders, and only from approved tickets** | MIT | 2026-12-01 |
| [TraderAlice/OpenAlice](https://github.com/TraderAlice/OpenAlice) | Turns coding agents into local trading agents; orders go through a git-like stage → commit → push approval flow | AGPL-3.0 | 2026-11-22 |
| [GiacomoGhi/ath-quant-desk](https://github.com/GiacomoGhi/ath-quant-desk) | Role playbooks for an AI-run systematic desk: whoever builds a strategy does not verify it, and the hold-out stays sealed until the strategy is final. Includes a replay dashboard. Requires AlgoTradingHub. | MIT | 2026-11-20 |
| [chrisworsey55/atlas-gic](https://github.com/chrisworsey55/atlas-gic) | Agents rewrite their own prompts based on market feedback ("prompts are the weights, Sharpe is the loss"). The README also promotes a paid platform. | MIT | 2026-09-22 |
| [Superior-Trade/trading-terminal](https://github.com/Superior-Trade/trading-terminal) | Hyperliquid terminal: draw your market view on the chart, and an agent turns it into a setup and writes the Freqtrade strategy | Apache-2.0 | 2026-09-19 |
| [tradesdontlie/tradingview-mcp](https://github.com/tradesdontlie/tradingview-mcp) | Connects Claude Code to TradingView Desktop (charts, Pine Script, replay). ⚠️ Unofficial; may break on updates and may conflict with TradingView's terms. | MIT | 2026-07-28 |
| [666ghj/MiroFish](https://github.com/666ghj/MiroFish) | Multi-agent "swarm" simulation engine for scenario prediction | AGPL-3.0 | 2026-10-02 |
| [zadescoxp/calibrain-harness](https://github.com/zadescoxp/calibrain-harness) | Scores every model prediction against real market outcomes; demo/testnet accounts only (Bybit) | MIT | 2026-12-01 |

## Machine learning, RL and forecasting

| Project | What it does | License | Last commit |
|---|---|---|---|
| [microsoft/qlib](https://github.com/microsoft/qlib) | AI-oriented quant research platform: data, factors, models and backtests in one pipeline | MIT | 2026-10-08 |
| [AI4Finance-Foundation/FinRL](https://github.com/AI4Finance-Foundation/FinRL) | Deep reinforcement learning framework for finance | MIT | 2026-11-27 |
| [tensortrade-org/tensortrade](https://github.com/tensortrade-org/tensortrade) | Train RL agents to trade ("can they beat buy-and-hold?") | Apache-2.0 | 2026-02-09 |
| [shiyu-coder/Kronos](https://github.com/shiyu-coder/Kronos) | Foundation model that tokenizes candlesticks and forecasts the next ones, the way an LLM predicts the next word. A research model, not a signal. | MIT | 2026-04-13 |

## Quant research and statistics

| Project | What it does | License | Last commit |
|---|---|---|---|
| [bashtage/arch](https://github.com/bashtage/arch) | GARCH volatility models, plus **Hansen's SPA test**, which checks whether the best of many strategies is better than luck | Permissive (NCSA-style) | 2026-12-01 |
| [scikit-learn-contrib/MAPIE](https://github.com/scikit-learn-contrib/MAPIE) | Conformal prediction: wraps any ML model with statistically valid prediction intervals, so position size can shrink when the model is uncertain | BSD-3-Clause | 2026-11-30 |
| [skfolio/skfolio](https://github.com/skfolio/skfolio) | scikit-learn-compatible portfolio optimization (mean-variance, risk parity, hierarchical clustering) | BSD-3-Clause | 2026-12-01 |
| [MilesCranmer/PySR](https://github.com/MilesCranmer/PySR) | Symbolic regression: searches for the formula itself that fits your data | Apache-2.0 | 2026-11-23 |
| [X-DataInitiative/tick](https://github.com/X-DataInitiative/tick) | Time-dependent statistical models, notably Hawkes processes (events that trigger more events, e.g. order flow) | BSD-3-Clause | 2026-11-10 |

## Exchange connectivity and data libraries

| Project | What it does | License | Last commit |
|---|---|---|---|
| [ccxt/ccxt](https://github.com/ccxt/ccxt) | One unified API for 100+ crypto exchanges; many bots use it under the hood | MIT | 2026-12-01 |
| [Polymarket/py-clob-client](https://github.com/Polymarket/py-clob-client) | Official Python client for Polymarket's order book (CLOB) API | MIT | 2026-05-25 |
| [Polymarket/clob-client](https://github.com/Polymarket/clob-client) | Official TypeScript client for the same API | MIT | 2026-05-25 |
| [Polymarket/agents](https://github.com/Polymarket/agents) | Polymarket's framework for building AI agents. ⚠️ Last commit 2024-11. | MIT | 2024-11-05 |
| [ranaroussi/yfinance](https://github.com/ranaroussi/yfinance) | Yahoo Finance data. ⚠️ Unofficial (scrapes Yahoo), so it can break; fine for prototypes, risky in production. | Apache-2.0 | 2026-11-28 |
| [lit26/finvizfinance](https://github.com/lit26/finvizfinance) | FinViz data: screener, fundamentals, insider trades, news. ⚠️ Unofficial scraper. | MIT | 2026-11-18 |

## Dashboards and terminals

| Project | What it does | License | Last commit |
|---|---|---|---|
| [ErTasselli/OpenTerminal](https://github.com/ErTasselli/OpenTerminal) | Keyboard-driven, terminal-style dashboard built only on free public market data, with fallback data sources | MIT | 2026-10-06 |
| [Open-Dev-Society/OpenStock](https://github.com/Open-Dev-Society/OpenStock) | Open-source stock dashboard (Next.js, Finnhub data, TradingView widgets) | AGPL-3.0 | 2026-12-01 |
| [Fincept-Corporation/FinceptTerminal](https://github.com/Fincept-Corporation/FinceptTerminal) | Open-source financial terminal; a paid Enterprise edition also exists | AGPL-3.0 | 2026-11-19 |
| [cvxv666/fomo-robinhood-radar](https://github.com/cvxv666/fomo-robinhood-radar) | Tracks what well-performing traders are buying and labels signals FOLLOW / WATCH / DROP. Check its CI status before relying on it. | MIT | 2026-10-06 |

---

## Market data websites

### Stocks, macro, fundamentals

| Site | What it offers |
|---|---|
| [SEC EDGAR](https://www.sec.gov/edgar) | Official US company filings: 10-K, 10-Q, Form 4 insider trades. Free JSON API at `data.sec.gov` (send a descriptive `User-Agent`; max 10 requests per second). |
| [FRED](https://fred.stlouisfed.org) | Hundreds of thousands of macro series (rates, inflation, employment), free API key. For backtests, use **ALFRED** (the values as first published) to avoid look-ahead bias from later revisions. |
| [Yahoo Finance News](https://finance.yahoo.com/news/) | Market and company news, often used as a sentiment input. Use exact publish timestamps in backtests. |
| [Finviz](https://finviz.com/) | Stock screener, heatmaps, insider trades |
| [London Strategic Edge](https://londonstrategicedge.com/) | Large free archive of historical market data (stocks, macro, bonds, options) |
| [Artemis](https://www.artemis.ai/home) | Research dashboards for crypto, stocks, stablecoins and prediction markets |
| [Forex Factory](https://www.forexfactory.com/) | Economic calendar and forex forum |
| [Myfxbook](https://www.myfxbook.com/) | Verified forex account performance and sentiment |

### Crypto: on-chain, derivatives, sentiment

| Site | What it offers |
|---|---|
| [Coinalyze](https://coinalyze.net/) | Futures data: funding rates, open interest, liquidations |
| [CryptoQuant](https://cryptoquant.com/) | On-chain and exchange-flow data |
| [Santiment](https://app.santiment.net/) | On-chain and social metrics |
| [LunarCrush](https://lunarcrush.com/) | Social media sentiment |
| [Arkham](https://arkm.com/) | On-chain wallet and entity tracking |
| [Buildix](https://www.buildix.trade/) | Hyperliquid order-flow analytics (CVD, whales, liquidation maps); freemium |
| [Crypto Fundraising](https://crypto-fundraising.info/) | Crypto funding rounds and investor database |

### Paper trading and copy trading platforms

| Site | What it offers |
|---|---|
| [UpsideOnly](https://upsideonly.com/) | Free paper trading |
| [Invo](https://app.invoapp.com/) | Social and copy trading on DEX perpetuals |

> These are listed for discovery, not endorsement. Read the terms and risks before connecting any account or funds.

## Papers and curated lists

- [SSRN](https://papers.ssrn.com/): preprints of finance and economics papers, most of them free. A good place to check whether a "new" strategy idea has already been studied (and debunked).
- [paperswithbacktest/awesome-systematic-trading](https://github.com/paperswithbacktest/awesome-systematic-trading): a large curated list of libraries, documented strategies, books, videos and courses for systematic trading.

---

## Validation checklist

A backtest is a hypothesis, not proof. Before risking money:

- [ ] **Out-of-sample test.** Optimize on one period, then judge the strategy only on data it has never seen.
- [ ] **Walk-forward analysis.** Repeat the step above on rolling windows: optimize, then test on the next unseen slice.
- [ ] **Parameter sensitivity.** Nudge each parameter. A real edge is a **plateau**: neighbouring values also work. A single sharp peak is overfitting.
- [ ] **Monte Carlo reshuffle.** Shuffle the order of trades many times to see how much of the equity curve and drawdown came from luck in the sequence.
- [ ] **Sealed hold-out.** Keep a final slice of data untouched until the strategy is frozen. Use it once. If it fails, retire the strategy instead of re-tuning it.
- [ ] **Multiple-testing correction.** If you (or an AI agent) tried 1,000 variants, some will look great by pure chance. Use the **deflated Sharpe ratio** or **Hansen's SPA test** (in `arch`). A useful sanity check: run your search on pure random-walk prices. If it still finds "winners", your process is fooling you.
- [ ] **No look-ahead bias.** Only use data that was actually available at the time: publish timestamps for news, first-release values for macro data (ALFRED), point-in-time index membership.
- [ ] **No survivorship bias.** Include delisted stocks and dead coins, otherwise you only test on the winners.
- [ ] **Realistic costs.** Include fees, slippage, spread, funding and latency.
- [ ] **Backtest = live code.** Run the same strategy code in backtest, paper and live, or list every difference explicitly.
- [ ] **Judge expectancy, not win rate.** A 70% win rate with small wins and large losses still loses money. Report win rate together with average win/loss and expectancy.

## Red flags in social media trading content

- **"Comment X and I'll DM you the bot."** The value is behind a gate, and often there is a paid product behind it.
- **Annualized short tests.** "+250% average" from a 2–3 month backtest extrapolated to a year. Compounding a short lucky window inflates the number enormously.
- **Survivor accounts.** "$1k → $263k on Polymarket." Public winners are visible; the thousands of accounts that blew up with the same method are not.
- **Backtest presented as results.** A backtest of 100,000 variants will always contain a spectacular winner. Without multiple-testing correction, that is noise.
- **"The AI found the alpha."** AI makes testing ideas faster. It does not make bad ideas good, and it makes overfitting faster too.
- **Unverifiable stories.** "A student turned $1 into $400k." No code, no trades, no method.

---

## Project ideas

Portfolio-grade projects that teach real quant skills:

1. **The fake Bitcoin trap.** Let an AI agent hunt for strategies on synthetic Bitcoin prices made of pure noise. Whatever it "finds" shows how many ideas it implicitly tried. Then judge its real-data findings with the deflated Sharpe ratio. *(Python, vectorbt, Binance public data)*
2. **Order book mind reader.** Train a small transformer on Bitcoin order book data until it beats the microprice, then use probes and sparse autoencoders to check whether it reinvented the microprice internally. *(PyTorch, Binance public data)*
3. **Market maker fear gauge.** Estimate a real Hyperliquid market maker's risk aversion from its public quotes, fills and inventory, and find where the textbook (Avellaneda–Stoikov) model breaks. *(Hyperliquid API, SciPy, statsmodels)*
4. **Polymarket informed-flow test.** Measure how much informed money enters Polymarket before AI model releases, and how much a market maker should widen its quotes ahead of one. *(Polymarket APIs, pandas, statsmodels)*
5. **The hidden AI factor.** Use random matrix theory to extract an "AI factor" from S&P 500 returns and find non-tech stocks that quietly move with it. *(NumPy, pandas, a daily price source)*

---

## License notes

Licenses matter if you copy code into your own product:

- **MIT / Apache-2.0 / BSD:** permissive; keep the license notice.
- **GPL-3.0** (freqtrade, Lumibot, OctoBot, backtrader): if you distribute software that includes their code, you must release it under the GPL too.
- **AGPL-3.0** (OpenAlice, OpenStock, FinceptTerminal, MiroFish): like the GPL, but **running it as a web service also counts as distribution**. Copying their code into a hosted product means open-sourcing that product.
- **LGPL-3.0** (NautilusTrader): you can use the library from closed-source code; modifications to the library itself must be shared.
- **Apache-2.0 + Commons Clause** (vectorbt): free to use, but you may not sell a product or service whose value comes substantially from it.

This is a summary, not legal advice. Read each project's license.

## Contributing

Suggestions are welcome via issues or pull requests. Please include:

- the link and a one-line description of what it does
- the license and the date of the last commit
- why it helps someone build a trading bot (not just "it's popular")

No paid signals, no referral links, no unverifiable performance claims.

## License

This list is released under [CC0 1.0](LICENSE): use it however you like. The linked projects have their own licenses.
