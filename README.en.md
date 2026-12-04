<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-en-dark.svg"><img alt="trade-bot-starter: A starting point for building your own trading bot" src="assets/banner-en-light.svg" width="100%"></picture>
</p>

<p align="center">
  <a href="README.md"><img alt="Türkçe (main page)" src="https://img.shields.io/badge/T%C3%BCrk%C3%A7e-0E0F18?style=for-the-badge"></a>
  <a href="README.en.md"><img alt="English (this page)" src="https://img.shields.io/badge/English-FF7200?style=for-the-badge"></a>
  <br>
  <img alt="46 GitHub repos" src="https://img.shields.io/badge/GitHub%20repos-46-FF7200?style=flat-square&labelColor=0E0F18">
  <img alt="Last full check: 2026-12-04" src="https://img.shields.io/badge/last%20full%20check-2026--12--04-FF7200?style=flat-square&labelColor=0E0F18">
  <img alt="License: CC0" src="https://img.shields.io/badge/license-CC0-FF7200?style=flat-square&labelColor=0E0F18">
</p>

A curated, hand-checked starting point for people who want to **build their own trading bot**: open-source frameworks, AI agent desks, backtesting and quant libraries, data sources, a 7-day learning path, and the validation habits that separate a real edge from a lucky backtest.

> **Not financial advice.** Everything here is for learning and building. Most strategies lose money once fees, slippage and overfitting are accounted for. Paper-trade first, then risk only what you can afford to lose.

**How this list was checked (last full check: 2026-12-04):** every GitHub repo below was confirmed to exist, its license and last commit date were read from the repo itself, and each description was compared with the project's own README. "Last commit" is the date of the latest commit on the default branch on that day. Projects change fast: check the repo before you rely on it. Recent changes: [Updates](#updates).

---

## Start here

<table>
<tr><th>I'm just starting</th><th>I have a bot, something is missing</th></tr>
<tr><td>

1. [Algo vs quant](#algo-trading-vs-quant-trading)
2. [7-day learning plan](#learning-7-day-starter-plan)
3. [Suggested path](#suggested-path)
4. [Which tool should I pick?](#which-tool-should-i-pick)
5. [Safety checklist](#safety-checklist-before-running-any-bot)

</td><td>

1. [Validation checklist](#validation-checklist)
2. [Field notes](#field-notes-lessons-from-building-bots)
3. [Where to find strategy ideas](#where-to-find-strategy-ideas)
4. [AI agents and trading desks](#ai-agents-and-trading-desks)
5. [Red flags](#red-flags-in-social-media-trading-content)

</td></tr>
</table>

## Contents

**01 · Start**

- [Algo trading vs quant trading](#algo-trading-vs-quant-trading)
- [Suggested path](#suggested-path)
- [Learning: 7-day starter plan](#learning-7-day-starter-plan)

**02 · Tools**

- [Which tool should I pick?](#which-tool-should-i-pick)
- [Bot frameworks and execution engines](#bot-frameworks-and-execution-engines)
- [Backtesting](#backtesting)
- [AI agents and trading desks](#ai-agents-and-trading-desks)
- [Machine learning, RL and forecasting](#machine-learning-rl-and-forecasting)
- [Quant research and statistics](#quant-research-and-statistics)
- [Exchange connectivity and data libraries](#exchange-connectivity-and-data-libraries)
- [Exchange, broker and data APIs](#exchange-broker-and-data-apis)
- [Dashboards and terminals](#dashboards-and-terminals)

**03 · Data and ideas**

- [Market data websites](#market-data-websites)
- [Where to find strategy ideas](#where-to-find-strategy-ideas)
- [Papers and curated lists](#papers-and-curated-lists)

**04 · Validate and stay safe**

- [Validation checklist](#validation-checklist)
- [Safety checklist before running any bot](#safety-checklist-before-running-any-bot)
- [Field notes: lessons from building bots](#field-notes-lessons-from-building-bots)
- [Red flags in social media trading content](#red-flags-in-social-media-trading-content)

**05 · Extras**

- [Project ideas](#project-ideas)
- [License notes](#license-notes)
- [Updates](#updates)
- [Contributing](#contributing)

---

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/part1-en-dark.svg"><img alt="01/05 Start" src="assets/part1-en-light.svg" width="100%"></picture>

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

Getting from an idea to a live bot takes seven steps. **05 is a gate:** an idea that fails it goes back to 04 and you try another. The step you skip is usually the expensive one.

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/path-en-dark.svg"><img alt="Suggested path: 01 Learn, 02 Pick a market, 03 Get data, 04 Find an idea and backtest it, 05 Validate (back to 04 if it fails), 06 Paper trade, 07 Go live small" src="assets/path-en-light.svg" width="100%"></picture>

**01 · Learn.** Writing code before the concepts settle means writing code without seeing where it goes wrong. The [7-day plan](#learning-7-day-starter-plan) is for this.

**02 · Pick a market.** Crypto trades 24/7 and its APIs are easy to reach. US stocks need a broker account. Start with one market.

**03 · Get data.** Free sources first: [Market data websites](#market-data-websites). A backtest is only as trustworthy as its data.

**04 · Find an idea, backtest it.** Take one from [Where to find strategy ideas](#where-to-find-strategy-ideas) and test it with a fast tool (e.g. vectorbt). The goal here is to kill the idea cheaply, not to prove it.

**05 · Validate.** Run the [validation checklist](#validation-checklist). If it fails, go back to 04. This is where most strategies die, and that is a good thing: an idea that dies here never cost you money.

**06 · Paper-trade** on a testnet or paper account, with the same code you will run live. Compare the results with the backtest.

**07 · Go live small**, with hard limits on position size and total loss. Read the [safety checklist](#safety-checklist-before-running-any-bot) first.

---

## Learning: 7-day starter plan

| Day | Resource | What you get |
|---|---|---|
| 1 | [Quantra: For Beginners in Quantitative Trading (YouTube playlist)](https://www.youtube.com/watch?v=7Ga8pSlsr8A&list=PLvoal9WEcFgIJXRLQrszAnSXDdiC5Sh9W) | What quantitative trading is. Watch the first videos on day 1; the playlist has 35. |
| 2–3 | [freeCodeCamp: Algorithmic Trading Using Python, full course](https://www.youtube.com/watch?v=xfzGZB4HhEE) ([article](https://www.freecodecamp.org/news/algorithmic-trading-using-python-course/), [code](https://github.com/nickmccullum/algorithmic-trading-python)) | An equal-weight S&P 500 fund, a momentum strategy and a value screener in Python |
| 4 | [Quantra: Introduction to Machine Learning and AI for Trading (free course)](https://quantra.quantinsti.com/course/introduction-to-machine-learning-for-trading) | How supervised, unsupervised and reinforcement learning are applied to market data |
| 5–6 | Your own project | Pick a stock universe, build a momentum strategy, backtest it, then run the [validation checklist](#validation-checklist) |
| 7 | [Jane Street Real-Time Market Data Forecasting (Kaggle)](https://www.kaggle.com/competitions/jane-street-real-time-market-data-forecasting) | A forecasting task on real-world market data, a good first taste of quant ML |

> ⚠️ The freeCodeCamp course uses the **IEX Cloud** API, which was shut down on 31 Aug 2024. Swap in another data source (e.g. yfinance for prototyping, or your broker's API) when you follow along.

---

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/part2-en-dark.svg"><img alt="02/05 Tools" src="assets/part2-en-light.svg" width="100%"></picture>

## Which tool should I pick?

A starting point in the list by need. Details are in the tables below.

| You want | Look at |
|---|---|
| A crypto bot: one tool from backtest to live trading | [Freqtrade](https://github.com/freqtrade/freqtrade) |
| A crypto bot with a web UI and ready-made strategies | [OctoBot](https://github.com/Drakkar-Software/OctoBot) |
| Stocks and crypto, with broker integrations | [Lumibot](https://github.com/Lumiwealth/lumibot), [LEAN](https://github.com/QuantConnect/Lean) |
| The same strategy code in backtest and live | [NautilusTrader](https://github.com/nautechsystems/nautilus_trader) |
| Scanning many parameter combinations fast | [vectorbt](https://github.com/polakowo/vectorbt) |
| Market making and arbitrage | [Hummingbot](https://github.com/hummingbot/hummingbot) |
| HFT backtesting that models queue position and latency | [hftbacktest](https://github.com/nkaz001/hftbacktest) |
| Research and decisions with AI agents | [AI agents and trading desks](#ai-agents-and-trading-desks) |

## Bot frameworks and execution engines

| Project | What it does | License | Last commit |
|---|---|---|---|
| [freqtrade/freqtrade](https://github.com/freqtrade/freqtrade) | Crypto bot: strategy development, backtesting, hyperparameter optimization, live trading and Telegram control. Includes **FreqAI**, a module for adaptive ML models that retrain periodically. | GPL-3.0 | 2026-12-03 |
| [hummingbot/hummingbot](https://github.com/hummingbot/hummingbot) | Market making and arbitrage across many centralized and decentralized exchanges | Apache-2.0 | 2026-11-18 |
| [nautechsystems/nautilus_trader](https://github.com/nautechsystems/nautilus_trader) | Event-driven platform with a Rust core and Python strategies. **The same strategy code runs in backtest and live**, which removes a whole class of backtest-vs-live bugs. | LGPL-3.0 | 2026-12-04 |
| [QuantConnect/Lean](https://github.com/QuantConnect/Lean) | QuantConnect's open-source engine (C#); strategies in Python or C#; stocks, options, futures, crypto | Apache-2.0 | 2026-12-02 |
| [jesse-ai/jesse](https://github.com/jesse-ai/jesse) | Python framework for researching and backtesting crypto strategies, with a simple syntax | MIT | 2026-12-03 |
| [Lumiwealth/lumibot](https://github.com/Lumiwealth/lumibot) | Write, backtest and deploy strategies, including AI agents; broker integrations include Alpaca, Interactive Brokers, Schwab, Tradier and crypto exchanges via CCXT | GPL-3.0 | 2026-12-02 |
| [Drakkar-Software/OctoBot](https://github.com/Drakkar-Software/OctoBot) | Crypto bot with a web UI and ready-made strategies | GPL-3.0 | 2026-11-19 |
| [alexanderwanyoike/the0](https://github.com/alexanderwanyoike/the0) | Self-hosted trading engine (Docker/Kubernetes); bots run as containers; ships an MCP server so AI coding agents can deploy and debug bots | Apache-2.0 | 2026-11-30 |
| [asavinov/intelligent-trading-bot](https://github.com/asavinov/intelligent-trading-bot) | Generates ML-based trading signals and sends them to Telegram | MIT | 2026-11-29 |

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
| [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) | Agentic finance research in the terminal: a main agent plans the research and briefs specialist agents (equity research, macro strategy, quant research, risk analysis); every figure in the answer cites its source. Works with OpenAI, Anthropic, Google, DeepSeek, OpenRouter or self-hosted models. ⚠️ The quick-start installer pipes a script into `sh`: read it first. | Apache-2.0 | 2026-11-25 |
| [HKUDS/Vibe-Trading](https://github.com/HKUDS/Vibe-Trading) | A personal trading agent: research, backtests and data tools (including SEC filings) | MIT | 2026-12-03 |
| [galleonlabs/hypergrok-trading-desk](https://github.com/galleonlabs/hypergrok-trading-desk) | A 7-role Hyperliquid trading desk for AI agents; **only one role can place orders, and only from approved tickets** | MIT | 2026-12-02 |
| [TraderAlice/OpenAlice](https://github.com/TraderAlice/OpenAlice) | Turns coding agents into local trading agents; orders go through a git-like stage → commit → push approval flow | AGPL-3.0 | 2026-11-22 |
| [GiacomoGhi/ath-quant-desk](https://github.com/GiacomoGhi/ath-quant-desk) | Role playbooks for an AI-run systematic desk: whoever builds a strategy does not verify it, and the hold-out stays sealed until the strategy is final. Includes a replay dashboard. Requires AlgoTradingHub. | MIT | 2026-11-20 |
| [chrisworsey55/atlas-gic](https://github.com/chrisworsey55/atlas-gic) | Agents rewrite their own prompts based on market feedback ("prompts are the weights, Sharpe is the loss"). The README also promotes a paid platform. | MIT | 2026-09-22 |
| [Superior-Trade/trading-terminal](https://github.com/Superior-Trade/trading-terminal) | Hyperliquid terminal: draw your market view on the chart, and an agent turns it into a setup and writes the Freqtrade strategy | Apache-2.0 | 2026-09-19 |
| [666ghj/MiroFish](https://github.com/666ghj/MiroFish) | Multi-agent "swarm" simulation engine for scenario prediction | AGPL-3.0 | 2026-10-02 |
| [zadescoxp/calibrain-harness](https://github.com/zadescoxp/calibrain-harness) | Scores every model prediction against real market outcomes; demo/testnet accounts only (Bybit) | MIT | 2026-12-01 |

## Machine learning, RL and forecasting

<details>
<summary>Open the list (4 entries)</summary>

| Project | What it does | License | Last commit |
|---|---|---|---|
| [microsoft/qlib](https://github.com/microsoft/qlib) | AI-oriented quant research platform: data, factors, models and backtests in one pipeline | MIT | 2026-10-08 |
| [AI4Finance-Foundation/FinRL](https://github.com/AI4Finance-Foundation/FinRL) | Deep reinforcement learning framework for finance. Its README points to [FinRL-X / FinRL-Trading](https://github.com/AI4Finance-Foundation/FinRL-Trading) (Apache-2.0) for live trading and production work. | MIT | 2026-11-27 |
| [tensortrade-org/tensortrade](https://github.com/tensortrade-org/tensortrade) | Train RL agents to trade ("can they beat buy-and-hold?") | Apache-2.0 | 2026-02-09 |
| [shiyu-coder/Kronos](https://github.com/shiyu-coder/Kronos) | Foundation model that tokenizes candlesticks and forecasts the next ones, the way an LLM predicts the next word. A research model, not a signal. | MIT | 2026-04-13 |

</details>

## Quant research and statistics

<details>
<summary>Open the list (5 entries)</summary>

| Project | What it does | License | Last commit |
|---|---|---|---|
| [bashtage/arch](https://github.com/bashtage/arch) | GARCH volatility models, plus **Hansen's SPA test**, which checks whether the best of many strategies is better than luck | Permissive (NCSA-style) | 2026-12-03 |
| [scikit-learn-contrib/MAPIE](https://github.com/scikit-learn-contrib/MAPIE) | Conformal prediction: wraps any ML model with statistically valid prediction intervals, so position size can shrink when the model is uncertain | BSD-3-Clause | 2026-11-30 |
| [skfolio/skfolio](https://github.com/skfolio/skfolio) | scikit-learn-compatible portfolio optimization (mean-variance, risk parity, hierarchical clustering) | BSD-3-Clause | 2026-12-02 |
| [astroautomata/PySR](https://github.com/astroautomata/PySR) | Symbolic regression: searches for the formula itself that fits your data | Apache-2.0 | 2026-11-23 |
| [X-DataInitiative/tick](https://github.com/X-DataInitiative/tick) | Time-dependent statistical models, notably Hawkes processes (events that trigger more events, e.g. order flow) | BSD-3-Clause | 2026-11-10 |

</details>

## Exchange connectivity and data libraries

<details>
<summary>Open the list (7 entries)</summary>

| Project | What it does | License | Last commit |
|---|---|---|---|
| [ccxt/ccxt](https://github.com/ccxt/ccxt) | One unified API for 100+ crypto exchanges; many bots use it under the hood | MIT | 2026-12-03 |
| [ranaroussi/yfinance](https://github.com/ranaroussi/yfinance) | Yahoo Finance data. ⚠️ Unofficial (scrapes Yahoo), so it can break; fine for prototypes, risky in production. | Apache-2.0 | 2026-11-28 |
| [alpacahq/alpaca-py](https://github.com/alpacahq/alpaca-py) | Official Python SDK for Alpaca: US stock trading (including a paper-trading account) and market data | Apache-2.0 | 2026-12-01 |
| [hyperliquid-dex/hyperliquid-python-sdk](https://github.com/hyperliquid-dex/hyperliquid-python-sdk) | Official Python SDK for the Hyperliquid exchange | MIT | 2026-12-03 |
| [rsheftel/pandas_market_calendars](https://github.com/rsheftel/pandas_market_calendars) | Exchange trading calendars (holidays, early closes) so a stock bot never "trades" on a closed market | MIT | 2026-11-25 |
| [TA-Lib/ta-lib-python](https://github.com/TA-Lib/ta-lib-python) | Python wrapper for TA-Lib: 150+ technical indicators implemented in C | BSD-2-Clause | 2026-11-27 |
| [lit26/finvizfinance](https://github.com/lit26/finvizfinance) | FinViz data: screener, fundamentals, insider trades, news. ⚠️ Unofficial scraper. | MIT | 2026-11-18 |

</details>

## Exchange, broker and data APIs

<details>
<summary>Open the list (9 entries)</summary>

Official documentation and free data endpoints worth knowing before you write a line of code.

| Resource | What it offers |
|---|---|
| [Binance public data](https://data.binance.vision/) ([GitHub](https://github.com/binance/binance-public-data)) | Free historical archives: spot and futures klines, aggTrades, and futures `metrics` (open interest). No API key needed. The archive keeps delisted symbols, which helps avoid survivorship bias. |
| [Binance Spot Testnet](https://testnet.binance.vision/) | Free sandbox for rehearsing order flow with fake balances |
| [Bybit V5 API: all-liquidation stream](https://bybit-exchange.github.io/docs/v5/websocket/public/all-liquidation) | Public WebSocket feed of liquidations |
| [Hyperliquid API docs](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/websocket/subscriptions) | REST and WebSocket API of the Hyperliquid perpetuals exchange |
| [Alpaca](https://alpaca.markets/) | US stock broker with a trading API and a paper-trading environment; market data API including news |
| [MetaTrader 5 Python package](https://www.mql5.com/en/docs/python_metatrader5) ([PyPI](https://pypi.org/project/MetaTrader5/)) | MetaQuotes' official package (MIT). It connects to an MT5 terminal running on the same computer: pulls bars and ticks, reads the account and positions, and sends orders with `order_send`. The data comes from the server of the broker the terminal is logged in to. Wheels are Windows-only; macOS and Linux need Wine. |
| [Massive (formerly Polygon.io)](https://massive.com/) | Real-time and historical market data for stocks, options, indices, forex and crypto. Polygon.io was renamed Massive on 30 Oct 2025; `api.polygon.io` still works alongside `api.massive.com`. |
| [SEC `company_tickers.json`](https://www.sec.gov/files/company_tickers.json) | Ticker → CIK mapping, the key you need for every EDGAR API call |
| [Telegram Bot API](https://core.telegram.org/bots/api) | The usual way to push signals and alerts from a bot to your phone |

> **Data-format traps found the hard way:** in Binance `aggTrades`, `is_buyer_maker=true` means the **seller** was the aggressor; header rows exist in recent archive files but not in older ones; spot data timestamps switch from milliseconds to microseconds from 1 Jan 2025 onwards; and timestamp conventions in the futures `metrics` files differ between files, which can silently leak future data into open-interest features. In Bybit's liquidation stream, the side field is the side of the **liquidated position**, the opposite convention to Binance's order side.

</details>

## Dashboards and terminals

<details>
<summary>Open the list (4 entries)</summary>

| Project | What it does | License | Last commit |
|---|---|---|---|
| [ErTasselli/OpenTerminal](https://github.com/ErTasselli/OpenTerminal) | Keyboard-driven, terminal-style dashboard built only on free public market data, with fallback data sources | MIT | 2026-10-06 |
| [Open-Dev-Society/OpenStock](https://github.com/Open-Dev-Society/OpenStock) | Open-source stock dashboard (Next.js, Finnhub data, TradingView widgets) | AGPL-3.0 | 2026-12-02 |
| [Fincept-Corporation/FinceptTerminal](https://github.com/Fincept-Corporation/FinceptTerminal) | Open-source financial terminal; a paid Enterprise edition also exists | AGPL-3.0 | 2026-11-19 |
| [cvxv666/fomo-robinhood-radar](https://github.com/cvxv666/fomo-robinhood-radar) | Finds fomo.family traders worth watching on Robinhood Chain and labels signals FOLLOW / WATCH / DROP. ⚠️ Its deployment asks you to export your browser session to a server: understand those scripts before running them. | MIT | 2026-10-06 |

</details>

---

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/part3-en-dark.svg"><img alt="03/05 Data and ideas" src="assets/part3-en-light.svg" width="100%"></picture>

## Market data websites

<details>
<summary>Open the list (17 entries)</summary>

### Stocks, macro, fundamentals

| Site | What it offers |
|---|---|
| [SEC EDGAR](https://www.sec.gov/edgar) | Official US company filings: 10-K, 10-Q, Form 4 insider trades. Free JSON API at `data.sec.gov` (send a descriptive `User-Agent`; max 10 requests per second). |
| [FRED](https://fred.stlouisfed.org) | 850,000+ economic time series from 127 sources (rates, inflation, employment), free API key. For backtests, use **ALFRED** (the values as first published) to avoid look-ahead bias from later revisions. |
| [Yahoo Finance News](https://finance.yahoo.com/news/) | Market and company news, often used as a sentiment input. Use exact publish timestamps in backtests. |
| [Finviz](https://finviz.com/) | Stock screener, heatmaps, insider trades |
| [London Strategic Edge](https://londonstrategicedge.com/) | Large free archive of historical market data (stocks, macro, bonds, options) |
| [Artemis](https://www.artemis.ai/home) | Research dashboards for crypto, stocks and stablecoins |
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
| [UpsideOnly](https://upsideonly.com/) | Free paper trading on real markets with no deposit. Promises to trade successful strategies with company capital and offers weekly leaderboard prizes (Perpetuals.com group); read the payout terms. |
| [Invo](https://app.invoapp.com/) | Social and copy trading on DEX perpetuals |

> These are listed for discovery, not endorsement. Read the terms and risks before connecting any account or funds.

</details>

## Where to find strategy ideas

Most "new" strategies have already been tested by someone. Before you build one, find the original paper or script, read how it was tested, then run it through the [validation checklist](#validation-checklist) yourself.

### Academic papers

| Source | What you get |
| --- | --- |
| [SSRN](https://papers.ssrn.com/) | Preprints of finance and economics papers, most of them free. Strategy papers often appear here before a journal publishes them. Good for checking whether an idea has already been studied (and debunked). |
| [arXiv q-fin](https://arxiv.org/archive/q-fin) | Free preprints in quantitative finance. Start with q-fin.TR (Trading and Market Microstructure), q-fin.ST (Statistical Finance), q-fin.PM (Portfolio Management) and q-fin.CP (Computational Finance). |
| [IDEAS / RePEc](https://ideas.repec.org/) | Free index of economics and finance research: over 5.6 million items from 2,400+ archives, most with full text. |
| [NBER Working Papers](https://www.nber.org/papers) | Papers older than 18 months are open access. Newer ones are limited to 3 free papers a year without a subscription. |
| [Google Scholar](https://scholar.google.com/) | Searches across all of the above. **Cited by** shows newer papers that re-tested (or refuted) a result, **Since year** shows recent work, and the envelope icon sets up email alerts. |
| [Semantic Scholar](https://www.semanticscholar.org/) | Free AI-powered search over 200M+ papers, run by the non-profit Ai2. |
| [Quantpedia](https://quantpedia.com/) | A database of strategy ideas extracted from academic papers. About 70 strategies are free; the rest (with source-paper links, rules and code) are paid. |

### Search operators that find papers fast

Google search operators are a quick way to find PDFs. These queries were run on 2026-12-02 and each returned relevant papers:

```
filetype:pdf "momentum strategy" backtest
site:arxiv.org "trading strategy" cryptocurrency momentum
site:ssrn.com intitle:"pairs trading"
filetype:pdf "mean reversion" "trading strategy" site:edu after:2024-01-01
```

- `filetype:pdf` returns only PDFs; quotes force an exact phrase.
- `site:` limits results to one site (`site:edu` = university sites); `intitle:` requires the words in the title.
- `after:YYYY-MM-DD` drops older results; `OR` widens the search, `-word` excludes a word.
- Before trusting a paper's returns, read its sample period, trading costs and holding period. Published effects tend to shrink: McLean & Pontiff (2016), "Does Academic Research Destroy Stock Return Predictability?", *Journal of Finance* 71(1), 5–32, studied 97 published return predictors and found their returns fell after publication.

### Community strategies: TradingView

[TradingView Indicators and Strategies](https://www.tradingview.com/scripts/) is a library of 100,000+ scripts published by users and written in Pine Script. Filter by type **Strategy** and switch on **Open-source only** to read the code, not just the chart.

- A published backtest shows the author's best case. Check that commission and slippage are set in the strategy's properties, and watch for repainting (signals that change after the bar has closed).
- Treat a script as an idea to re-test on your own data, not as a finished bot.

---

## Papers and curated lists

- [paperswithbacktest/awesome-systematic-trading](https://github.com/paperswithbacktest/awesome-systematic-trading): a large curated list of libraries, documented strategies, books, videos and courses for systematic trading.
- Key papers worth reading in full:
  - Bailey & López de Prado (2014), "The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and Non-Normality", *Journal of Portfolio Management* 40(5), 94–107.
  - Gao, Han, Li & Zhou (2018), "Market intraday momentum", *Journal of Financial Economics* 129(2). The first half-hour return of the S&P 500 ETF predicts the last half-hour.
  - Heston, Korajczyk & Sadka (2010), "Intraday patterns in the cross-section of stock returns", *Journal of Finance* 65(4).
  - Lou, Polk & Skouras (2019), "A tug of war: overnight versus intraday expected returns", *Journal of Financial Economics* 134(1).
  - Before trading any of these, check the paper's own holding period against your costs: many intraday effects are smaller than a retail round trip.

---

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/part4-en-dark.svg"><img alt="04/05 Validate and stay safe" src="assets/part4-en-light.svg" width="100%"></picture>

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

## Safety checklist before running any bot

Trading bots touch money and API keys. That makes them a favourite disguise for attackers, and the place where a small slip costs the most. The list is in five groups, and each item says why it matters. Go through it before you run anything from this list or anywhere else.

### 1. Before you run the code

- [ ] **Read before you run.** Check install scripts (`curl … | sh`, npm `postinstall` hooks, `setup.py`), open issues and recent commits.
- [ ] **Stars, download counts and YouTube walkthroughs are not a security review.** All of them can be faked. Kaspersky's [GitVenom report](https://securelist.com/gitvenom/115528/) found hundreds of fake repos, one of them posing as a Telegram bot that manages Bitcoin wallets. SlowMist [reported](https://cointelegraph.com/news/solana-trading-bot-github-malware-scam) a repo imitating a Solana trading bot that stole wallet credentials. Check Point [found](https://www.helpnetsecurity.com/2026/06/19/fake-github-stars-crypto-stealing-malware/) trading tools made to look trustworthy with fake stars, inflated download counts and YouTube videos.
- [ ] **Watch for impostors.** Typosquatted package names and copycat forks are common. The `cryptoaitools` package on PyPI looked like a working trading bot and drained wallets ([Checkmarx](https://checkmarx.com/blog/cryptocurrency-enthusiasts-targeted-in-multi-vector-supply-chain-attack/)). Install from the official repo, with the exact package name its README gives.
- [ ] **Pin your dependencies.** Put version numbers in `requirements.txt` and use hash checking where you can ([pip: secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/)), so a new, malicious release of a package does not get installed silently.
- [ ] **Isolate untrusted code.** Run it in a container or VM, on a testnet or paper account first.
- [ ] **"Paste this into your browser console" is a red flag.** Even when the tool asking is real, it can hand your logged-in session to someone else.

### 2. Keys and wallets

- [ ] **Never give a bot your seed phrase or your main wallet's private key.** Use a separate wallet that holds only money you can afford to lose.
- [ ] **Lock down exchange API keys.** Trade permission only, withdrawals off, IP restriction on, one key per bot, and 2FA on the exchange account. Some exchanges already enforce this: Binance gives unrestricted-IP HMAC keys no permission beyond reading ([Binance](https://www.binance.com/en/support/faq/360002502072)). A tool that needs withdrawal permission for normal trading is a serious red flag.
- [ ] **Revoke a leaked key first, clean up second.** Deleting it from a commit is not enough (see below). Binance also [recommends](https://www.binance.com/en/academy/articles/what-are-api-keys-and-security-types) deleting a key and creating a new one if it was pushed to git. GitGuardian's 2026 report found that 64% of leaked secrets confirmed valid in 2022 had still not been revoked in 2026 ([GitGuardian](https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026-pr)).
- [ ] **It is not just the exchange key.** Telegram bot tokens, dashboard passwords, JWT secrets and AI service keys follow the same rules.

### 3. Git and GitHub

- [ ] **Ignore every `.env` variant, not just `.env`.** Files like `.env.local` and `.env.production` do not match a plain `.env` rule. A leading `!` re-includes a file ([git docs](https://git-scm.com/docs/gitignore)), so the template stays committed:

  ```gitignore
  # Secrets: every .env variant, but keep the template
  .env
  .env.*
  !.env.example
  *.pem
  *.key
  secrets/
  ```

- [ ] **`.gitignore` does not protect a file that is already committed.** The [git docs](https://git-scm.com/docs/gitignore) say tracked files are not affected. Untrack it first with `git rm --cached .env`, then commit.
- [ ] **Deleting in a later commit does not delete it from history.** The key stays in old commits, in forks and in other people's clones. [GitHub's guide](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) also makes revoking or rotating the key the first step.
- [ ] **Config files carry keys too.** In frameworks like Freqtrade the key and secret live in `config.json`. Leave those fields empty and pass the key through an environment variable (e.g. `FREQTRADE__EXCHANGE__KEY`, see [Freqtrade](https://www.freqtrade.io/en/stable/configuration/)). Look inside a config before you share it or screenshot it.
- [ ] **Scan before you commit.** [gitleaks](https://github.com/gitleaks/gitleaks) as a pre-commit hook blocks a commit that contains a secret, and `gitleaks git -v .` scans the whole history. Turn on secret scanning in your repo settings on GitHub. Push protection for users is on by default and stops secrets from being pushed to public repos ([GitHub](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)).
- [ ] **If an AI assistant writes your code, read the diff before you commit.** GitGuardian's 2026 report counted 28.65 million new secrets leaked on public GitHub in 2025. Commits co-authored by an AI assistant leaked at about twice the overall rate, and 24,008 secrets turned up in MCP config files ([GitGuardian](https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026/)). Do not paste a key into a prompt or an MCP config in plain text.

### 4. Servers, containers and logs

- [ ] **If you use Docker, write a `.dockerignore`.** `COPY . .` copies `.env` into the image. Deleting it on the next line does not help: the file stays in the earlier layer. Research cited by Truffle Security found secrets in about 9% of roughly 400,000 Docker Hub images ([Truffle Security](https://trufflesecurity.com/blog/how-secrets-leak-out-of-docker-images)). Put the lines above into `.dockerignore` too, and pass keys as environment variables at runtime.
- [ ] **Never write keys to logs.** OWASP advises against logging access tokens, passwords and encryption keys directly ([OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)). Debug prints and request/response dumps are the usual leak.
- [ ] **Careful with screen recordings and screen sharing.** An open `.env`, a key on a terminal or a commit message can be read in a video. Close those windows before you start recording.

### 5. While it runs

- [ ] **Put hard limits in code.** A maximum position size, a daily loss limit that stops the bot, and an alert when either one triggers.
- [ ] **Have a way to stop it by hand.** You should be able to cancel open orders and shut the bot down with one command. Try it once on a paper account.

## Field notes: lessons from building bots

Hard-won lessons from real bot projects. Each one cost days to learn.

- **Check the cost gate first.** Compare the move you are trying to capture with the round-trip cost (fees + spread + slippage) before anything else. One project targeted 0.033% moves against 0.04–0.10% round-trip fees, which is mathematically impossible, and nobody noticed because the R-multiple accounting was wrong. A simple rule: no signal fires unless the expected move is several times the round-trip cost.
- **A signal can be real and still uneconomic.** A high-turnover signal can pass every statistical test and still lose after costs. Measure the break-even cost per trade.
- **Paper fills are not fills.** Many paper modes fill instantly at the signal price, so a "100% fill rate" measures the simulator, not the market. Measure whether the market actually traded through your limit price while the order was live.
- **Limit orders suffer adverse selection.** On fast markets, a discounted limit buy often fills exactly when the price is moving against you. A paper account's instant fills hide this.
- **Keep a written trial count.** Every hypothesis, variant and grid cell you test raises the Sharpe ratio that pure noise is expected to produce. In one documented study, 102 trials pushed the noise bar to an annualized Sharpe of about 3.1. Only **new data** and a **pre-registered hypothesis** lower the bar.
- **Pre-register kill criteria.** Write the thresholds that would reject the idea before you look at the data, and do not tune them afterwards.
- **Give every search a control.** Score a feature that cannot predict anything (for example, the minute of the hour) alongside your candidates. If the control looks as "good" as your findings, your findings mean nothing.
- **Use the bootstrap for skewed payoffs.** When a loss is −1 and a win is +19 (cheap long-shot positions), a t-statistic answers the wrong question. Bootstrap confidence intervals do not assume normality.
- **Report results without the best trade.** One trade can carry a whole result. Always print the total "and without its best trade".
- **Cut a finding up before believing it.** Time slices, leave-one-out and price bands: a fluke flips sign when cut, a real effect keeps its sign and just loses power.
- **Scan the grid anchor.** When you resample to 4h or 8h bars, the result can depend on which hour the grid starts. Re-run every phase; if only midnight UTC works, it is an artifact.
- **Forward-fill only.** Slow features (such as 5-minute open interest) must only ever be carried forward. Backfilling or interpolating creates a beautiful backtest that cannot be traded, and nothing raises an error.
- **Reject stale data.** Stamp every signal with its data source, the time the data was valid for, and the price at signal time; refuse to act if the data is too old.
- **Match by label, never by position.** When an API returns paired IDs (like Up/Down outcome tokens), map them by their outcome label. A positional assumption once inverted every trade of a bot.

## Red flags in social media trading content

- **"Comment X and I'll DM you the bot."** The value is behind a gate, and often there is a paid product behind it.
- **Annualized short tests.** "+250% average" from a 2–3 month backtest extrapolated to a year. Compounding a short lucky window inflates the number enormously.
- **Survivor accounts.** "$1k → $263k." Public winners are visible; the thousands of accounts that blew up with the same method are not.
- **Backtest presented as results.** A backtest of 100,000 variants will always contain a spectacular winner. Without multiple-testing correction, that is noise.
- **"The AI found the alpha."** AI makes testing ideas faster. It does not make bad ideas good, and it makes overfitting faster too.
- **Unverifiable stories.** "A student turned $1 into $400k." No code, no trades, no method.

---

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/part5-en-dark.svg"><img alt="05/05 Extras" src="assets/part5-en-light.svg" width="100%"></picture>

## Project ideas

Portfolio-grade projects that teach real quant skills:

1. **The fake Bitcoin trap.** Let an AI agent hunt for strategies on synthetic Bitcoin prices made of pure noise. Whatever it "finds" shows how many ideas it implicitly tried. Then judge its real-data findings with the deflated Sharpe ratio. *(Python, vectorbt, Binance public data)*
2. **Order book mind reader.** Train a small transformer on Bitcoin order book data until it beats the microprice, then use probes and sparse autoencoders to check whether it reinvented the microprice internally. *(PyTorch, Binance public data)*
3. **Market maker fear gauge.** Estimate a real Hyperliquid market maker's risk aversion from its public quotes, fills and inventory, and find where the textbook (Avellaneda–Stoikov) model breaks. *(Hyperliquid API, SciPy, statsmodels)*
4. **The hidden AI factor.** Use random matrix theory to extract an "AI factor" from S&P 500 returns and find non-tech stocks that quietly move with it. *(NumPy, pandas, a daily price source)*

---

## License notes

Licenses matter if you copy code into your own product:

- **MIT / Apache-2.0 / BSD:** permissive; keep the license notice.
- **GPL-3.0** (freqtrade, Lumibot, OctoBot, backtrader): if you distribute software that includes their code, you must release it under the GPL too.
- **AGPL-3.0** (OpenAlice, OpenStock, FinceptTerminal, MiroFish): like the GPL, but **running it as a web service also counts as distribution**. Copying their code into a hosted product means open-sourcing that product.
- **LGPL-3.0** (NautilusTrader): you can use the library from closed-source code; modifications to the library itself must be shared.
- **Apache-2.0 + Commons Clause** (vectorbt): free to use, but you may not sell a product or service whose value comes substantially from it.

This is a summary, not legal advice. Read each project's license.

## Updates

Changes to the list, newest first. Details are in the commit history.

| Date | Change |
|---|---|
| 2026-12-04 | Added: the MetaTrader 5 Python package (Exchange, broker and data APIs). |
| 2026-12-04 | Safety checklist expanded into five groups: fake trading-bot repos, `.env.*` and `.gitignore` traps, git history, config files, gitleaks, AI-assisted commits, Docker, logs. Every item is sourced. |
| 2026-12-04 | New look: brand-colour banner and part strips (light/dark mode), badges, "Start here", "Which tool should I pick?", a suggested-path diagram with step notes, collapsible long reference lists. No list entries changed. |
| 2026-12-04 | Full check: all 45 repos and 38 links re-checked. Updated PySR's new home (astroautomata/PySR), two last-commit dates and the UpsideOnly description. |
| 2026-12-04 | Removed prediction-market platforms and related suggestions: they are blocked in Türkiye and treated as illegal betting there. |
| 2026-12-04 | The main page is now Turkish; this English version moved to README.en.md. |
| 2026-12-03 | New section: [Where to find strategy ideas](#where-to-find-strategy-ideas) (SSRN, arXiv, Google Scholar, Quantpedia, search operators, TradingView). |
| 2026-12-03 | Check pass: dropped a deleted repo, updated archived clients, fixed descriptions, added the [safety checklist](#safety-checklist-before-running-any-bot). |
| 2026-12-03 | Added exchange, broker and data APIs, SDKs, field notes and key papers. |
| 2026-12-02 | First version: frameworks, AI desks, quant libraries, data sources, learning plan. |

## Contributing

Suggestions are welcome via issues or pull requests. Please include:

- the link and a one-line description of what it does
- the license and the date of the last commit
- why it helps someone build a trading bot (not just "it's popular")

No paid signals, no referral links, no unverifiable performance claims.

## License

This list is released under [CC0 1.0](LICENSE): use it however you like. The linked projects have their own licenses.
