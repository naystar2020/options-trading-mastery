# Options Trading Mastery: Indian Markets Training Program

Dec 15, 2026 · @Nayan Bahua

A 12-week, self-paced program that takes you from "what is a call option" to a paper-traded, journaled, risk-controlled options routine on NSE, at roughly 8 to 10 hours a week. Every module pairs videos, reading, a hands-on exercise and a quiz, and the rules quoted are current as of December 2026.

## How this program works

**The reality check first.** SEBI's own research found that about 93% of individual F&O traders lost money over FY22 to FY24, averaging roughly ₹2 lakh each including costs ([SEBI-linked summary](https://aibi.org.in/Sebipr/Updated_SEBI_Study_Reveals_93_percentage_of_Individual_Traders_Incurred_Losses_in_Equity_F&O_between_FY22_and_FY24.pdf)), and a newer [SEBI study covering FY25 to FY26](https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1787233506209.pdf) (August 2026) revisits the question. This program is built around that fact: learn the mechanics, learn to size and survive, and paper trade before real money.

**The 12-week map**

| Weeks | Module | What you can do at the end |
| --- | --- | --- |
| 1-2 | 1. Foundations | Read an option chain, draw any single-leg payoff by hand |
| 3-4 | 2. Pricing and Greeks | Explain a premium, and predict how delta, theta and vega change it |
| 5 | 3. Indian market mechanics | State lot sizes, expiries, margin, STT and tax treatment correctly |
| 6-7 | 4. Tools for trade setups | Build a pre-trade checklist from OI, PCR, IV, levels and order blocks |
| 8-10 | 5. Strategies | Choose and construct the right strategy for a view and a volatility regime |
| 11 | 6. Risk and psychology | Size every trade with a written rule and keep a journal |
| 12 | 7. Paper trading and capstone | Present a tested playbook and pass the go-live checklist |

**A typical week (about 9 hours)**

| Block | Time | What to do |
| --- | --- | --- |
| Watch | 3 h | The module's videos at normal speed, pausing to redraw payoffs |
| Read | 2 h | The assigned chapters, with notes in your own words |
| Quiz | 1 h | Take the module quiz closed-book, then check the answer key |
| Practice | 3 h | The exercise: option chain study, payoff sketches, paper trades |

**Ground rules**

1. Score at least 80% on a module quiz before moving on. Re-read the chapters behind every wrong answer.
2. No real-money option trades until the Week 12 go-live checklist is complete.
3. Keep one notebook or spreadsheet for the whole program: every concept summary, every paper trade, every mistake.
4. Check any number in this document against the exchange circular or your broker before relying on it. Lot sizes, margins and taxes change.

This is education, not investment advice. Options carry a risk of losing your whole premium, and sellers can lose far more than they receive.

## Module 1: Foundations (Weeks 1-2)

By the end of Week 2 you can read an option chain and sketch the expiry payoff of any single option, long or short.

**Learn**

- A derivative takes its value from an underlying: here, an index such as Nifty 50 or a stock.
- A call gives the buyer the right to buy at the strike. A put gives the right to sell at the strike. The seller (writer) takes the obligation and keeps the premium.
- Key terms: strike, premium, expiry, lot size, open interest, moneyness (in, at or out of the money).
- Index options are European style and cash settled. Stock options are physically settled, so the delivery obligation matters (see the Varsity chapter on physical settlement in Module 3).

At expiry, the profit or loss per unit for a single option is:

```math
\text{Long call} = \max(S - K, 0) - P \qquad \text{Long put} = \max(K - S, 0) - P
```

Here S is the settlement price, K the strike and P the premium. A seller's result is the same number with the sign flipped. Multiply by the lot size for rupees.

**Watch**

| Video | What it covers | Time |
| --- | --- | --- |
| [Zerodha Varsity: Complete Guide to Options Trading (playlist)](https://www.youtube.com/playlist?list=PLX2SHiKfualFiusiT9G5uE9jU3vetvW2x) | Watch the first four: introduction, option jargon, long call and short call, put buy and sell | About 1.5 h |
| [Varsity options video series](https://zerodha.com/varsity/module/options-trading/) | The same module as slides plus narration, if you prefer the site player | About 2 h |
| [Sensibull: free options courses](https://web.sensibull.com/learn-options-trading) | Beginner course on calls, puts, strike, premium and expiry, in English and Hindi | About 1.5 h |

**Read** (Zerodha Varsity, Module 5, Options Theory)

| Chapter | Focus |
| --- | --- |
| [Introduction to options](https://zerodha.com/varsity/chapter/introduction-to-options/) | Right versus obligation, buyer versus seller |
| [The call option](https://zerodha.com/varsity/chapter/call-option-basics/) | The core idea, with a worked example |
| [Basic option jargon](https://zerodha.com/varsity/chapter/basic-option-jargons/) | Terms you will see on every option chain |
| [Buying a call option](https://zerodha.com/varsity/chapter/buying-a-call-option/) and [selling a call option](https://zerodha.com/varsity/chapter/sellingwriting-a-call-option/) | Payoff shapes and break-even |
| [Put option: buying](https://zerodha.com/varsity/chapter/the-put-option-buying/) and [selling](https://zerodha.com/varsity/chapter/the-put-option-selling/) | The mirror image of calls |
| [Summarizing call and put options](https://zerodha.com/varsity/chapter/summarizing-call-put-options/) | A one-page comparison of all four positions |
| [Moneyness of an option contract](https://zerodha.com/varsity/chapter/moneyness-of-an-option-contract/) | ITM, ATM and OTM, intrinsic value |

**Practice**

1. Open a live option chain (your broker's, or [NiftyTrader's free chain](https://www.niftytrader.in/nse-option-chain)). Identify the ATM strike, the five strikes either side, and each one's premium, open interest and volume.
2. On paper, draw the expiry payoff for a long call, short call, long put and short put at the ATM strike. Mark the break-even and the maximum profit and loss on each.
3. Write one sentence on why the seller's risk and the buyer's risk are shaped differently.

**Quiz 1** (10 questions, closed book, pass mark 8/10; answers in the Quiz answer keys section). Assume Nifty trades near 25,700 and one Nifty lot is 65 units.

1. Who pays the premium when an option is bought?
   - A) The seller pays the buyer
   - B) The buyer pays the seller
   - C) Both pay equal premium
   - D) The exchange pays both
2. What is the maximum loss on a long put?
   - A) Unlimited
   - B) The strike price times the lot size
   - C) The premium paid times the lot size
   - D) Zero, because the buyer has a right
3. With Nifty at 25,700, which call is out of the money?
   - A) 25,500 CE
   - B) 25,700 CE
   - C) 25,900 CE
   - D) None of them
4. You buy one lot of the 25,800 CE at ₹110. Nifty settles at 26,000 on expiry. What is your net profit?
   - A) ₹5,850
   - B) ₹13,000
   - C) ₹7,150
   - D) A loss of ₹7,150
5. What is the break-even at expiry for that same 25,800 CE bought at ₹110?
   - A) 25,690
   - B) 25,800
   - C) 25,910
   - D) 26,110
6. You sell one lot of the 25,600 PE and receive ₹80. Nifty settles at 25,400. What is your result?
   - A) A profit of ₹5,200
   - B) A loss of ₹7,800
   - C) A loss of ₹13,000
   - D) A profit of ₹7,800
7. Which position has theoretically unlimited loss?
   - A) Long call
   - B) Long put
   - C) Short call
   - D) Long call plus long put
8. How are Nifty index options settled at expiry?
   - A) By physical delivery of shares
   - B) In cash
   - C) By delivery of an ETF
   - D) At the buyer's choice of cash or delivery
9. What does a European-style option allow?
   - A) Exercise at any time before expiry
   - B) Exercise only at expiry
   - C) Exercise only on the last Thursday
   - D) Exercise only by the seller
10. When is a put option in the money?
    - A) Spot is below the strike
    - B) Spot is above the strike
    - C) Spot equals the strike
    - D) Always, if the premium is above zero

## Module 2: Pricing and the Greeks (Weeks 3-4)

By the end of Week 4 you can say why an option costs what it does, and predict roughly how its price reacts to a move in the index, a day passing, or a change in volatility.

**Learn**

- Premium = intrinsic value + time value. Intrinsic value is what the option would pay if exercised now. Time value is the rest, and it decays to zero at expiry.
- Implied volatility (IV) is the market's expected movement, backed out of option prices. India VIX is NSE's gauge of the 30-day volatility implied by Nifty options.
- Rule of thumb: expected one-day move in percent is about VIX ÷ 16, and expected one-week move is about VIX ÷ 7. At a VIX of 14 that is roughly 0.9% a day, or about 225 Nifty points at 25,700.
- IV rank and IV percentile place today's IV against the past year. High readings mean options are rich relative to their own history. Low readings mean they are cheap.

| Greek | Measures | Long option holder | Seller of the option |
| --- | --- | --- | --- |
| Delta | Premium change per 1-point move in the underlying | Calls positive, puts negative; ATM is about 0.5 | The opposite sign |
| Gamma | How fast delta itself changes | Positive: delta grows as you become right | Negative: delta turns against you on big moves |
| Theta | Premium lost per day to time passing | Negative: you pay rent daily | Positive: you collect it |
| Vega | Premium change per 1 percentage point change in IV | Positive: rising IV helps | Negative: rising IV hurts |

Gamma and theta peak for at-the-money options close to expiry. That is why expiry-day option buying feels fast and why most of it loses money.

**Worked example (illustrative numbers):** Nifty 25,700, you buy the ATM call for ₹120. Delta 0.5, theta −8 a day, vega 6, lot 65.

| If this happens | Approximate premium change | Per lot |
| --- | --- | --- |
| Nifty rises 40 points | +₹20 | +₹1,300 |
| One day passes, nothing else moves | −₹8 | −₹520 |
| IV falls 3 points after an event | −₹18 | −₹1,170 |

**Watch**

| Video | What it covers | Time |
| --- | --- | --- |
| [Zerodha Varsity: Complete Guide to Options Trading (playlist)](https://www.youtube.com/playlist?list=PLX2SHiKfualFiusiT9G5uE9jU3vetvW2x) | Continue past the first four: moneyness, Greeks, volatility | About 2 h |
| [Quantsapp: IV Rank and Percentile tutorials](https://www.quantsapp.com/learn/videos/implied-volatility-ivr-ivp) | India VIX, IV behaviour around events, choosing to buy or sell options from IV rank | About 1 h |
| [Sensibull: free courses on Greeks](https://web.sensibull.com/learn-options-trading) | Greeks and safe trading, in English and Hindi | About 1.5 h |
| [Opstra feature walkthrough](https://www.youtube.com/watch?v=M17vJfYKf9k) | See Greeks and payoff curves on a live Indian option chain | About 0.5 h |

**Read** (Zerodha Varsity, Module 5, Options Theory)

| Chapter | Focus |
| --- | --- |
| [Delta, part 1](https://zerodha.com/varsity/chapter/the-option-greeks-delta-part-1/), [part 2](https://zerodha.com/varsity/chapter/delta-part-2/), [part 3](https://zerodha.com/varsity/chapter/delta-part-3/) | Delta as sensitivity, as a probability proxy, and as position size |
| [Gamma, part 1](https://zerodha.com/varsity/chapter/gamma-part-1/) and [part 2](https://zerodha.com/varsity/chapter/gamma-part-2/) | Why delta moves and what that does to risk |
| [Theta](https://zerodha.com/varsity/chapter/theta/) | Time decay and how it accelerates |
| [Understanding volatility](https://zerodha.com/varsity/chapter/understanding-volatility-part-1/), [historical volatility](https://zerodha.com/varsity/chapter/volatility-calculation-historical/), [normal distribution](https://zerodha.com/varsity/chapter/volatility-normal-distribution/), [applications](https://zerodha.com/varsity/chapter/volatility-applications/) | Where IV and expected-range ideas come from |
| [Vega](https://zerodha.com/varsity/chapter/vega/) | Sensitivity to IV |
| [Greek interactions](https://zerodha.com/varsity/chapter/greek-interactions/) and [the Greek calculator](https://zerodha.com/varsity/chapter/greek-calculator/) | How the Greeks combine; a worked calculator |
| [India VIX and implied volatility, before buying or selling options](https://www.religareonline.com/blog/how-to-use-india-vix-and-implied-volatility-before-buying-or-selling-options/) | Using VIX and IV rank in practice |
| [Charles Schwab: using IV percentiles and rankings](https://www.schwab.com/learn/story/using-implied-volatility-percentiles) | Definitions of IV rank versus percentile (US examples, same logic) |

**Practice**

1. Pick five Nifty strikes on a live chain. Record each one's premium, intrinsic value, time value, delta and IV.
2. Compute expected one-day and one-week moves from today's India VIX. Compare them with the straddle price for the nearest expiry.
3. Take one ATM call and one OTM call. Predict which loses more rupees to a flat day, then check with the Greeks shown on your platform.
4. Write a half-page note, in your own words: "Why a correct view can still lose money on an option."

**Quiz 2** (10 questions, pass mark 8/10). Nifty is at 25,700 and the lot is 65.

1. Nifty is 25,700. The 25,500 CE trades at ₹260. What is its time value?
   - A) ₹60
   - B) ₹200
   - C) ₹260
   - D) ₹0
2. What is the approximate delta of an at-the-money call?
   - A) 0.5
   - B) 1.0
   - C) 0
   - D) −0.5
3. A call with delta 0.5 gains about how much per lot if Nifty rises 40 points, all else equal?
   - A) ₹1,300
   - B) ₹2,600
   - C) ₹650
   - D) ₹20
4. Which Greek measures the loss of premium as days pass?
   - A) Delta
   - B) Gamma
   - C) Theta
   - D) Vega
5. Who benefits from time decay?
   - A) Option buyers
   - B) Option sellers
   - C) Neither
   - D) Only futures traders
6. Gamma is largest for which option?
   - A) Deep in the money, long-dated
   - B) Deep out of the money
   - C) At the money, close to expiry
   - D) Any option when IV is zero
7. Vega measures the premium's sensitivity to what?
   - A) A 1-point move in the underlying
   - B) A 1 percentage point change in IV
   - C) One day passing
   - D) A change in interest rates
8. You buy an ATM option before quarterly results. After results the index is flat and IV drops sharply. What most likely happens to your premium?
   - A) It rises
   - B) It falls
   - C) It is unchanged
   - D) It doubles
9. What is true of a put option's delta?
   - A) Positive, between 0 and 1
   - B) Negative, between −1 and 0
   - C) Always 0.5
   - D) Equal to the call's delta at the same strike
10. A high IV percentile generally tells you what?
    - A) Options are expensive relative to their own past year
    - B) Buy options, because the market will rise
    - C) Theta is zero
    - D) The index will fall

## Module 3: Indian market mechanics (Week 5)

By the end of Week 5 you know what one Nifty or Bank Nifty trade actually costs, how it settles, what margin it blocks and how the profit is taxed. Rules in this area change often, so each fact below names where to re-check it.

**Contract facts as of December 2026**

| Item | Current rule | Check it at |
| --- | --- | --- |
| Nifty 50 lot size | 65 units, from the 6 January 2026 weekly expiry | [NSE circular on lot sizes](https://nsearchives.nseindia.com/content/circulars/FAOP70616.pdf) |
| Bank Nifty lot size | 30 units, from the 27 January 2026 monthly expiry | [NSE circular on lot sizes](https://nsearchives.nseindia.com/content/circulars/FAOP70616.pdf) |
| Nifty expiry | Weekly, on Tuesday | [Dhan expiry calendar](https://dhan.co/fno-expiry-calendar/) |
| Bank Nifty expiry | Monthly only, no weekly series; NSE expiries fall on Tuesdays | [ICICI Direct note on revised expiry days](https://www.icicidirect.com/futures-and-options/articles/revised-expiry-days-for-nse-futures-and-options) |
| Sensex expiry (BSE) | Weekly, on Thursday | [ICICI Direct note on revised expiry days](https://www.icicidirect.com/futures-and-options/articles/revised-expiry-days-for-nse-futures-and-options) |
| Minimum index contract value | ₹15 lakh when a contract is introduced; lots are reset to keep values roughly ₹15 to ₹20 lakh | [Univest summary of the SEBI F&O rules](https://univest.in/blogs/sebi-fo-rules-2026-lot-size-weekly-expiry-margin-stt-changes) |
| Option premium | Buyers pay the full premium upfront; no broker leverage for buying | [Univest summary of the SEBI F&O rules](https://univest.in/blogs/sebi-fo-rules-2026-lot-size-weekly-expiry-margin-stt-changes) |
| Weekly expiries | One benchmark index per exchange | [Univest summary of the SEBI F&O rules](https://univest.in/blogs/sebi-fo-rules-2026-lot-size-weekly-expiry-margin-stt-changes) |
| STT on options | 0.15% of premium on the sell side; 0.15% of intrinsic value if a bought option is exercised; from 1 April 2026 | [Zerodha support: STT](https://support.zerodha.com/category/account-opening/resident-individual/ri-charges/articles/how-is-the-securities-transaction-tax-stt-calculated) |
| Calendar spread margin benefit | Not given on single-stock derivatives when one leg expires that day, from 5 May 2026 | [Zerodha announcement](https://zerodha.com/z-connect/updates/removal-of-calendar-spread-margin-benefit-for-single-stock-derivatives-on-expiry-day-from-may-5-2026) |

One lot of Nifty is about ₹16.7 lakh of notional value at 25,700 (65 × 25,700). Each Nifty point is worth ₹65 per lot, and each Bank Nifty point ₹30.

**Learn**

- Margin: sellers of options block SPAN plus exposure margin, and a hedged position blocks far less than a naked one. Buyers pay only the premium.
- Costs per trade: brokerage, STT, exchange charges, GST, SEBI fees and stamp duty. STT is rounded to the nearest rupee. On a short option at ₹100 with a 65 lot, STT is about ₹10, small per trade but a large share of a scalper's profit over a year.
- Settlement: index options are cash settled. Single-stock options are physically settled, so an in-the-money stock option held into expiry can leave you owing or receiving shares.
- Tax: F&O profit is generally treated as non-speculative business income, taxed at your slab rate. Business losses can be carried forward and set off against business income in later years. Turnover and audit rules are technical, so use the Varsity chapters below and confirm with a chartered accountant.
- Broker setup: pick a SEBI-registered broker, enable the F&O segment (brokers usually ask for income proof), use two-factor login, and learn the broker's margin and charges calculators before your first trade.

**Watch**

| Video | What it covers | Time |
| --- | --- | --- |
| [Varsity: Futures Trading video series](https://zerodha.com/varsity/module/futures-trading-futures-trading/) | Margins, mark-to-market and leverage, which carry straight over to option selling | About 2 h |
| [Varsity: options video series](https://zerodha.com/varsity/module/options-trading/) | Revisit the settlement and M2M parts | About 1 h |
| [Sensibull: free courses](https://web.sensibull.com/learn-options-trading) | Safe trading and margin basics for options | About 1 h |

**Read**

| Chapter | Focus |
| --- | --- |
| [Margins and mark-to-market](https://zerodha.com/varsity/chapter/margin-m2m/) | SPAN, exposure and daily M2M |
| [Using the margin calculator](https://zerodha.com/varsity/chapter/margin-calculator-part-1/) | Margin for single and hedged positions |
| [Options M2M and P&L](https://zerodha.com/varsity/chapter/options-m2m-and-pl/) | How an open option position is marked daily |
| [Quick note on physical settlement](https://zerodha.com/varsity/chapter/quick-note-on-physical-settlement-2/) | What happens to stock options at expiry |
| [Classifying your market activity](https://zerodha.com/varsity/chapter/classifying-your-market-activity/) and [taxation for traders](https://zerodha.com/varsity/chapter/taxation-for-traders/) | Investor versus trader, F&O as business income |
| [Turnover, balance sheet and P&L](https://zerodha.com/varsity/chapter/turnover-balance-sheet-and-pl/) and [ITR forms](https://zerodha.com/varsity/chapter/itr-forms/) | Reporting your F&O activity |
| [NSE circular: revision in lot sizes](https://nsearchives.nseindia.com/content/circulars/FAOP70616.pdf) | A primary source, short enough to read in full |

**Optional certification:** [NISM Series VIII, Equity Derivatives](https://www.nism.ac.in/equity-derivatives/) is a 100-mark, 2-hour exam with a 60% pass mark, 25% negative marking, a fee of ₹1,500 plus gateway charges and 3-year validity. It is mandated for brokerage staff, not for retail traders, but its syllabus is a good self-test after Module 5.

**Practice**

1. Use your broker's margin calculator to compare the margin for a short ATM Nifty put versus the same put hedged with a lower-strike long put. Record both numbers.
2. Use a brokerage and charges calculator ([Zerodha's](https://zerodha.com/brokerage-calculator) or your broker's) to price one round-trip Nifty option trade at ₹100 in and ₹120 out. Note STT, exchange charges and GST separately.
3. Build a one-page "contract card" for Nifty and Bank Nifty: lot, tick value, expiry, settlement, margin per lot, cost per trade.

**Quiz 3** (10 questions, pass mark 8/10)

1. What is the Nifty 50 lot size from the January 2026 series?
   - A) 25
   - B) 50
   - C) 65
   - D) 75
2. Which is the shortest expiry cycle available for Bank Nifty options?
   - A) Daily
   - B) Weekly
   - C) Monthly
   - D) Quarterly
3. On which weekday do Nifty weekly options expire?
   - A) Monday
   - B) Tuesday
   - C) Wednesday
   - D) Thursday
4. How must an option buyer pay the premium?
   - A) Later, using broker leverage
   - B) In full, upfront
   - C) 50% now, 50% at expiry
   - D) Only the margin amount
5. What is the minimum value of an index derivatives contract when it is introduced?
   - A) ₹5 lakh
   - B) ₹10 lakh
   - C) ₹15 lakh
   - D) ₹25 lakh
6. What is the STT rate on the sell side of an option premium from 1 April 2026?
   - A) 0.0625%
   - B) 0.10%
   - C) 0.15%
   - D) 0.50%
7. You sell one lot (65 units) at a premium of ₹100. Roughly how much STT applies?
   - A) About ₹1
   - B) About ₹6.50
   - C) About ₹10
   - D) About ₹98
8. How is F&O income generally treated for tax in India?
   - A) Speculative business income
   - B) Non-speculative business income
   - C) Long-term capital gains
   - D) Income from other sources
9. How are single-stock options settled at expiry?
   - A) In cash
   - B) By physical delivery of shares
   - C) They are never settled
   - D) By the seller's choice
10. Is the NISM Series VIII certificate required for a retail trader to trade options?
    - A) Yes, for every retail trader
    - B) No, it is mandated for brokerage staff and optional for you
    - C) Only for option sellers
    - D) Only above ₹10 lakh of capital

## Module 4: Tools to find trade setups (Weeks 6-7)

By the end of Week 7 you can fill a one-page pre-trade checklist from market context, price levels, option-chain data and volatility, then say which of those inputs would make you skip the trade.

**The five-step setup framework**

1. Context: trend on the daily chart, India VIX level and direction, scheduled events (RBI policy, results, global data).
2. Levels: previous day high and low, swing highs and lows, VWAP, and order block zones on the daily and hourly charts.
3. Option-chain evidence: open interest walls, change in OI, PCR, max pain and the ATM straddle.
4. Volatility fit: IV rank or percentile decides whether you lean towards buying or selling premium.
5. Risk: a named invalidation level, a defined maximum loss in rupees and a position size that respects it (Module 6).

**Reading the option chain**

| Signal | How it is read | Caution |
| --- | --- | --- |
| Highest call OI above spot | Call wall, read as resistance, because writers defend sold strikes | Walls move; a close through a wall is information too |
| Highest put OI below spot | Put wall, read as support | Same |
| Change in OI | Where fresh positions were built today versus the prior session | OI shows positions, not who is hedged |
| PCR (put OI ÷ call OI) | Above 1: more put writing, usually read as supportive. Below 1: more call writing, read as capping | Read it with price, never alone |
| Max pain | The expiry price at which total payout to option holders is smallest | A tendency near expiry, not a rule |
| ATM straddle price | A rough market-implied move to expiry (a ₹260 straddle implies about ±260 points) | Event risk can break it |

| Price | Open interest | Usual reading |
| --- | --- | --- |
| Up | Up | Long buildup |
| Down | Up | Short buildup |
| Up | Down | Short covering |
| Down | Down | Long unwinding |

Example of a reading, from [Quantsapp's Nifty OI page](https://www.quantsapp.com/open-interest) as of the 14 December 2026 close for the 15 December expiry: call wall at 26,000, put wall at 25,500, PCR (OI) 0.75 and max pain 25,900. That described a market with heavier call writing, capped around 26,000 and supported near 25,500. It is a snapshot of how to read the numbers, not a forecast.

**Order blocks, in plain terms**

An order block is the last opposite candle before a move that breaks a swing high or low. The idea is that large orders sat in that candle and may defend it when price returns.

- A bullish block is the last down-close candle before a close above a swing high. A bearish block is the mirror image. The zone runs from that candle's high to its low.
- The first return to an untouched block is called a retest. A close through the block's far side breaks it, and it becomes a breaker block.
- Unfluke defines a swing high as a daily candle whose high is above the five candles before it and not below the five after it, and lists blocks only on liquid NSE stocks.
- Two honest caveats from that same guide: Smart Money Concepts have no official rulebook and no published evidence that they beat other methods, and blocks fail often. Different tools draw them differently, so check any block by hand on your own chart.

**Using a block with options (illustration only).** Nifty is at 25,700 and a bullish daily block sits at 25,450 to 25,520. A defined-risk idea is a bull put spread: sell the 25,400 PE and buy the 25,300 PE, so your invalidation is a daily close below the block and your maximum loss is capped by the spread width. Paper trade this pattern for several weeks before risking real money.

**Tool stack**

| Tool | Use it for | Notes |
| --- | --- | --- |
| [Quantsapp](https://www.quantsapp.com/open-interest) | OI walls, change in OI, PCR, max pain, option chain, IV analysis | States 30+ free options tools with a free account |
| [Sensibull](https://sensibull.com/) | Strategy builder, payoff graphs, learning courses | Has a free plan and free video courses |
| [Opstra by Definedge](https://opstra.definedgesecurities.com/) | Option analytics, strategy builder, simulator | Free with a Definedge demat; backtesting is in the PRO plan |
| [NiftyTrader](https://www.niftytrader.in/) | Live option chain and F&O analytics | Check which features are free |
| [Tredye Market Pulse](https://tredye.com/pulse/) | NIFTY and BANKNIFTY context, sector money flow, expected range from OI walls, IV and the straddle | The expected-range card I saw was labelled "Example data", so confirm what is live before using it |
| [TradingView](https://www.tradingview.com/script/u9srNn0o-Order-Blocks-Screener-Flux-Charts/) | Charting, replay, and an order block screener (Flux Charts) for up to 5 tickers | Indicator definitions vary by author |
| [Unfluke order blocks](https://unfluke.in/in/smart-money/order-blocks) | Daily order block list on liquid NSE stocks with a fixed, published rule | Free sign-up is offered |
| [OrderBlock](https://order-block.com/) and [JustTicks SMC screener](https://justticks.in/smc-screener) | Live order block boards and SMC tables for F&O stocks | I read these from search snippets only; test before relying |
| [Chartink](https://chartink.com/screener/copy-daily-order-block) | A user-built daily order block scan you can copy and edit | Community scans can be wrong; read the rule |
| [StockMock and AlgoTest](https://www.strike.money/reviews/definedge-opstra-alternatives) | Options backtesting on Indian indices | Named in Strike Money's tool comparison; check cost and data quality |

**Watch**

| Video | What it covers | Time |
| --- | --- | --- |
| [Quantsapp: option chain video tutorials](https://www.quantsapp.com/learn/videos/option-chain) | OI, change in OI, volume, IV and Greeks on an Indian chain | About 2 h |
| [Quantsapp webinar: option chain analysis](https://www.quantsapp.com/learn/webinars/option-chain-analysis-option-chain-explained-in-simple-words-options-trading-beg) | Option chain explained for beginners | About 1 h |
| [Opstra tutorial playlist](https://www.youtube.com/playlist?list=PLlPE6keXfCzqUeb0Tn3kJRKPtREhs68z_) | Strategy builder and simulator walkthroughs | About 1.5 h |
| [Varsity: Technical Analysis video series](https://zerodha.com/varsity/module/technical-analysis-video-series/) | Candles, support and resistance, trend, indicators | About 3 h |

**Read**

| Chapter | Focus |
| --- | --- |
| [Quantsapp: how to read an option chain](https://www.quantsapp.com/learn/how-to-read-option-chain) | A step-by-step reading order |
| [Quantsapp: how to analyse open interest](https://www.quantsapp.com/learn/open-interest/how-to-analyse-open-interest) | The four-step OI routine |
| [Varsity: Max pain and the PCR ratio](https://zerodha.com/varsity/chapter/max-pain-pcr-ratio/) | Definitions and limits |
| [Varsity: Technical Analysis module](https://zerodha.com/varsity/module/technical-analysis/) | Support and resistance, candlesticks, trend (22 chapters; read the first ten) |
| [Unfluke: order blocks guide](https://unfluke.in/blog/order-blocks-smc-guide) | A precise rule, BOS versus CHoCH, real examples from October 2026 |
| [Quantsapp: IV rank and percentile tutorials](https://www.quantsapp.com/learn/videos/implied-volatility-ivr-ivp) | Turning IV rank into buy-or-sell decisions |

**Practice: the 10-session checklist**

1. Before the open on each of 10 sessions, fill a sheet with: trend, India VIX, call wall, put wall, PCR, max pain, ATM straddle, IV percentile, nearest daily order block above and below price.
2. Write a one-line expectation, such as "range 25,500 to 26,000, bias neutral".
3. After the close, mark whether the range held and which signal was most useful.
4. After 10 sessions, count hits per signal. Keep the two you trust and drop the rest.

**Quiz 4** (10 questions, pass mark 8/10)

1. Price rises and open interest rises. What is the usual reading?
   - A) Long buildup
   - B) Short covering
   - C) Long unwinding
   - D) Short buildup
2. Price rises and open interest falls. What is the usual reading?
   - A) Long buildup
   - B) Short covering
   - C) Short buildup
   - D) Long unwinding
3. The strike with the highest put OI below spot is usually read as what?
   - A) Support
   - B) Resistance
   - C) Max pain
   - D) The ATM strike
4. How is PCR calculated from open interest?
   - A) Put OI divided by call OI
   - B) Call OI divided by put OI
   - C) Put volume minus call volume
   - D) Put premium divided by call premium
5. What is max pain?
   - A) The strike with the highest IV
   - B) The expiry price at which the total payout to option holders is smallest
   - C) The strike with the highest volume
   - D) The price where PCR equals 1
6. How is a bullish order block defined?
   - A) The first up candle after a gap
   - B) The last down-close candle before a close that breaks a swing high
   - C) The highest-volume candle of the week
   - D) Any candle touching a moving average
7. What does a close through the far side of an order block mean?
   - A) The block is confirmed
   - B) The block is broken and becomes a breaker block
   - C) The block resets
   - D) Nothing
8. The weekly ATM straddle costs ₹260. What is the rough market-implied move to expiry?
   - A) About ±260 points
   - B) About ±130 points
   - C) About ±520 points
   - D) Zero
9. IV percentile is 90 and you are moderately bullish. Which idea fits best?
   - A) Buy an outright ATM call, because IV is high
   - B) A bull put spread, selling rich premium with defined risk
   - C) A naked short straddle
   - D) Never trade when IV is high
10. Which statement about Smart Money Concepts and order blocks is most accurate?
    - A) They are proven to beat every other method
    - B) They are a way of reading charts with no official rulebook; tools define blocks differently and blocks often fail, so test before trading
    - C) They guarantee an 80% win rate
    - D) They only work on crypto

## Module 5: Options strategies for Indian markets (Weeks 8-10)

By the end of Week 10 you can match a market view and a volatility reading to a strategy, compute its maximum profit, maximum loss and break-evens by hand, and state the rules you would use to exit it.

**Choosing a strategy: view by volatility**

| View | IV cheap (low IV percentile) | IV rich (high IV percentile) |
| --- | --- | --- |
| Bullish | Long call, bull call spread | Bull put spread |
| Bearish | Long put, bear put spread | Bear call spread |
| Range-bound | Long calendar spread (advanced) | Iron condor, iron butterfly |
| Big move, direction unknown | Long straddle or strangle | Wait, unless a known event justifies paying up |

Short strangles and short straddles earn more premium but carry open-ended risk and high margin. Treat them as an advanced topic, not a starting point.

**Five core strategies, worked by hand**

Illustrative premiums with Nifty at 25,700 and a lot of 65. Real premiums will differ, so rebuild each trade in a strategy builder before you study it.

| Strategy | Legs | Max profit per lot | Max loss per lot | Break-even at expiry | Rough break-even win rate |
| --- | --- | --- | --- | --- | --- |
| Bull call spread | Buy 25,700 CE at 160, sell 25,900 CE at 75 (debit 85) | ₹7,475 | ₹5,525 | 25,785 | 42.5% |
| Bull put spread | Sell 25,500 PE at 95, buy 25,300 PE at 50 (credit 45) | ₹2,925 | ₹10,075 | 25,455 | 77.5% |
| Long straddle | Buy 25,700 CE at 150 and 25,700 PE at 140 (debit 290) | Large if the move is big | ₹18,850 | 25,410 and 25,990 | Depends on move size |
| Iron condor | Sell 25,400 PE at 60, buy 25,300 PE at 40, sell 26,000 CE at 55, buy 26,100 CE at 38 (credit 37) | ₹2,405 | ₹4,095 | 25,363 and 26,037 | 63% |
| Long call | Buy 25,800 CE at 110 | Unlimited | ₹7,150 | 25,910 | Depends on move size |

The last column is the share of trades that must win just to break even, ignoring costs and partial outcomes: maximum loss divided by maximum loss plus maximum profit. It shows why high-probability credit trades still lose money when one loss is several times a win.

**Execution habits for Indian markets**

- Buy the hedge leg before selling the short leg, or send a basket order. This keeps blocked margin low. In one Varsity example an iron condor blocked about ₹79,600 against about ₹1.96 lakh for the unhedged short strangle ([Varsity: Iron Condor](https://zerodha.com/varsity/chapter/iron-condor/)).
- Use limit orders and check the bid-ask spread. Illiquid strikes cost you more than brokerage.
- Know your expiry: Nifty weekly options expire on Tuesday and Bank Nifty has monthly expiries only (Module 3). Short-dated trades carry the highest gamma.
- Avoid carrying in-the-money single-stock options into expiry, since they settle by physical delivery.

**Exits and adjustments: write the rules before the trade**

These are common rules of thumb. Test them on paper before adopting any.

- Profit target: many traders close short-premium spreads after capturing 50% to 70% of the credit, because the remaining profit is small next to the gamma risk near expiry ([QuantFlo's iron condor guide](https://quantflo.com/iron-condor-strategy-india)).
- Loss limit: exit or adjust when the loss reaches a fixed multiple of the credit (1.5 to 2 times is a common starting point) or when the underlying closes beyond your invalidation level.
- Adjustments, such as rolling the tested side further out, usually bring in a smaller credit and a bigger commitment. Judge each one as a fresh trade, not as a rescue.
- Never add to a loser to "average down" a short option position.

**Watch**

| Video | What it covers | Time |
| --- | --- | --- |
| [Sensibull: How to trade options (free course)](https://web.sensibull.com/learn-options-trading) | A sequence of short episodes that includes buy-put-or-sell-call decisions and IV skew | About 3 h |
| [Opstra tutorial playlist](https://www.youtube.com/playlist?list=PLlPE6keXfCzqUeb0Tn3kJRKPtREhs68z_) | Building and simulating strategies on Indian option chains | About 1.5 h |
| [Sensibull: Learn Options Strategies](https://web.sensibull.com/learn-options-strategies) | Interactive pages per strategy: view, breakeven, risk, pros and cons | Self-paced |

**Read** (Zerodha Varsity, Module 6, Option Strategies)

| Chapter | Focus |
| --- | --- |
| [Orientation](https://zerodha.com/varsity/chapter/orientation/) | Why multi-leg strategies exist |
| [Bull call spread](https://zerodha.com/varsity/chapter/bull-call-spread/), [bull put spread](https://zerodha.com/varsity/chapter/bull-put-spread/) | Moderately bullish, defined risk |
| [Bear put spread](https://zerodha.com/varsity/chapter/bear-put-spread/), [bear call spread](https://zerodha.com/varsity/chapter/bear-call-spread/) | Moderately bearish, defined risk |
| [Call ratio back spread](https://zerodha.com/varsity/chapter/call-ratio-back-spread/), [put ratio back spread](https://zerodha.com/varsity/chapter/put-ratio-back-spread/) | Asymmetric payoffs for big moves |
| [Bear call ladder](https://zerodha.com/varsity/chapter/bear-call-ladder/) | A ladder structure, with its risks |
| [Long straddle](https://zerodha.com/varsity/chapter/the-long-straddle/), [short straddle](https://zerodha.com/varsity/chapter/the-short-straddle/), [long and short strangle](https://zerodha.com/varsity/chapter/the-long-short-strangle/) | Volatility trades |
| [Iron condor](https://zerodha.com/varsity/chapter/iron-condor/) | The range trade with defined risk and its margin advantage |
| [Max pain and PCR](https://zerodha.com/varsity/chapter/max-pain-pcr-ratio/) | Revisit from Module 4 |
| [Synthetic long and arbitrage](https://zerodha.com/varsity/chapter/synthetic-long-arbitrage/) | How puts, calls and futures relate |
| [Investopedia: iron condor](https://www.investopedia.com/terms/i/ironcondor.asp) and [Option Alpha: iron condor adjustments](https://optionalpha.com/strategies/iron-condor) | International explanations of structure and adjustments (US examples, same mechanics) |
| [TradingBlock free options course](https://www.tradingblock.com/options-trading-course) | A 26-strategy library and Greeks calculators (US-based) |

**Practice**

1. In the [Sensibull strategy builder](https://web.sensibull.com/option-strategy-builder), rebuild each strategy in the table on the live Nifty chain. Record max profit, max loss, break-evens, margin and the displayed probability of profit. Compare with your hand calculation.
2. For each strategy, write when you would use it, what would make you exit, and the one scenario that hurts it most.
3. Strategy drill. Choose a strategy for each scenario, with one line of reasoning (model answers are in the answer keys):
   1. Mildly bullish, IV percentile 85, no events this week.
   2. Expecting a large move after a policy announcement, IV percentile 20.
   3. Neutral for the next six trading days, India VIX falling, IV percentile 75.
   4. Bearish, IV percentile 20, want defined risk.
   5. Bullish on a stock, but you have no wish to take delivery of shares at expiry.

**Quiz 5** (10 questions, pass mark 8/10)

1. What is the maximum loss on a bull call spread?
   - A) The net debit paid, times the lot
   - B) The spread width, times the lot
   - C) Unlimited
   - D) Zero
2. You buy the 25,700 CE at 160 and sell the 25,900 CE at 75. What is the break-even at expiry?
   - A) 25,700
   - B) 25,785
   - C) 25,860
   - D) 25,900
3. A bull put spread sells the 25,500 PE at 95 and buys the 25,300 PE at 50, lot 65. What is the maximum loss per lot?
   - A) ₹2,925
   - B) ₹10,075
   - C) ₹13,000
   - D) Unlimited
4. Why does a credit spread like that need a high win rate to break even?
   - A) Brokerage is higher on credit spreads
   - B) Its maximum loss is several times its maximum profit, so wins must greatly outnumber losses
   - C) Theta is negative for sellers
   - D) It does not need a high win rate
5. An iron condor profits most when:
   - A) The index moves sharply in either direction
   - B) The index stays between the short strikes
   - C) IV rises sharply
   - D) The index gaps up at expiry
6. When does a long straddle lose most?
   - A) The index moves 3% in a day
   - B) The index stays flat while time passes and IV falls
   - C) IV rises
   - D) The index gaps
7. When entering a hedged spread, which leg should usually be placed first to keep margin low?
   - A) The long, protective leg
   - B) The short leg
   - C) Either one, margin is identical
   - D) Neither, use one combined order only
8. Which of these does NOT have defined risk?
   - A) Bull put spread
   - B) Iron condor
   - C) Short strangle
   - D) Bear call spread
9. You are bearish and IV percentile is 85. Which idea usually fits best?
   - A) Long ATM put
   - B) Bear call spread
   - C) Naked short put
   - D) Long straddle
10. Why do many traders close short-premium trades after capturing 50% to 70% of the credit?
    - A) Taxes are lower
    - B) The remaining profit is small relative to the gamma risk near expiry
    - C) The exchange requires it
    - D) Brokerage becomes free

## Module 6: Risk, position sizing and psychology (Week 11)

By the end of Week 11 you have a written rulebook that turns any trade idea into a number of lots, a maximum loss in rupees and a list of behaviours you will not allow yourself.

**Learn**

- Size from the maximum loss, never from the margin you can afford. Lots = risk budget ÷ maximum loss per lot, rounded down.
- A common guideline is to risk 1% to 2% of capital on one trade and to cap total open risk. Treat these as starting points to test on paper.
- One Nifty lot carries about ₹16.7 lakh of notional value at 25,700. A position that behaves like a future (delta near 1) moves about ₹16,700 for a 1% index move, whatever margin it blocks.
- Expectancy is the average result per trade. A high win rate can still lose money if losses are larger than wins.

```math
\text{Expectancy} = (\text{win rate} \times \text{average win}) - (\text{loss rate} \times \text{average loss})
```

**Sizing example.** Capital ₹5,00,000 and a 1% rule give a risk budget of ₹5,000 per trade. Using the Module 5 examples:

| Strategy | Max loss per lot | Lots allowed |
| --- | --- | --- |
| Iron condor, 100-point wings, credit 37 | ₹4,095 | 1 |
| Bull call spread, debit 85 | ₹5,525 | 0 |
| Bull put spread, 200-point width, credit 45 | ₹10,075 | 0 |
| Bull put spread, 100-point width, credit 25 | ₹4,875 | 1 |

The lesson: a small account cannot take every structure. Narrow the spread, choose a different strategy, or wait. Do not round the rule up to fit the trade.

**Psychology: common failure patterns and the control for each**

| Pattern | What it looks like | Control to write into your rulebook |
| --- | --- | --- |
| Revenge trading | Re-entering fast, or bigger, to win back a loss | A fixed pause after any loss; same size or half size on the next trade |
| Overtrading | Many small trades in a flat market | A maximum number of trades per day |
| FOMO | Chasing a move already underway | No entry without a completed checklist |
| Moving the stop | Widening the exit once the trade goes against you | Exit levels set and logged before entry; no edits that increase risk |
| Loss aversion | Holding losers, cutting winners early | Review of average win versus average loss each month |
| Confirmation bias | Reading only the signals that agree with your view | Record one reason the trade could fail before entering |

Set a daily loss limit (for example 2% of capital). When it is hit, you stop for the day. The purpose is to end decisions made under stress.

**Beware the ecosystem.** Tips groups, "guaranteed return" schemes, fake trading apps and dabba (off-exchange) trading are common around F&O. SEBI's investor site has awareness material on exactly these ([SEBI Investor](https://investor.sebi.gov.in/)). Check any adviser's registration on SEBI's website before paying for advice.

**Watch**

| Video | What it covers | Time |
| --- | --- | --- |
| [SEBI Investor: video learning modules](https://investor.sebi.gov.in/inv_aware_edu_videos.html) | Derivatives trading, futures and options, dos and don'ts, SEBI's awareness videos | About 1 h |
| [Mastering the Markets: The 1% Rule explained](https://www.youtube.com/watch?v=wjHWc_i4QkU) | Position sizing, and what ten losses in a row do at different risk levels (8 minutes) | 0.2 h |

**Read** (Zerodha Varsity, Module 9, Risk Management and Trading Psychology)

| Chapter | Focus |
| --- | --- |
| [Orientation note](https://zerodha.com/varsity/chapter/orientation-note/) and [Risk, part 1](https://zerodha.com/varsity/chapter/risk-part-1/) | How to think about risk |
| [Equity curve](https://zerodha.com/varsity/chapter/equity-curve/) and [expected returns](https://zerodha.com/varsity/chapter/expected-returns/) | Reading your own results |
| [Value at Risk](https://zerodha.com/varsity/chapter/var/) | A portfolio-level loss estimate |
| [Position sizing](https://zerodha.com/varsity/chapter/position-sizing/), [part 2](https://zerodha.com/varsity/chapter/position-sizing-active-traders-part-2/) and [part 3](https://zerodha.com/varsity/chapter/position-sizing-active-traders-part-3/) | Sizing for active traders |
| [Kelly's criterion](https://zerodha.com/varsity/chapter/kellys-criterion/) | Why full Kelly is too aggressive for most people |
| [Trading biases](https://zerodha.com/varsity/chapter/trading-biases/) and [part 2](https://zerodha.com/varsity/chapter/tradingbiases-p2/) | Cognitive traps, with examples |
| [Varsity Innerworth: Mind over markets](https://zerodha.com/varsity/module/innerworth/) | A long archive of trading-psychology essays; read the first ten |

**Practice: your trading rulebook (one page)**

1. Capital allocated to trading, and the amount you accept losing entirely.
2. Risk per trade, maximum open risk, daily loss limit, weekly loss limit.
3. Allowed strategies (defined-risk only, for now) and strategies you will not trade yet.
4. Maximum trades per day and the hours you will trade.
5. Your pre-trade checklist from Module 4.
6. Actions after a loss, after three losses in a row, and after a big win.
7. A journal with these columns, filled in for every paper trade:

| Date | Setup and levels | Strategy and lots | IV percentile | Entry | Planned exit and stop | Planned max loss (₹) | Result (₹) | Plan followed? | Emotion at entry and exit | Lesson |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |  |  |  |

**Quiz 6** (8 questions, pass mark 7/8)

1. Capital is ₹4,00,000 and you risk 1% per trade. A strategy's maximum loss is ₹1,600 per lot. How many lots may you trade?
   - A) 2
   - B) 3
   - C) 2.5
   - D) 5
2. Win rate 40%, average win ₹6,000, average loss ₹2,500. What is the expectancy per trade?
   - A) +₹900
   - B) −₹900
   - C) +₹3,500
   - D) ₹0
3. Which describes revenge trading?
   - A) Re-entering quickly or with larger size to win back a loss
   - B) Closing a trade at the profit target
   - C) Hedging a position with a spread
   - D) Waiting for the next signal
4. What is the purpose of a daily loss limit?
   - A) To raise your win rate
   - B) To stop trading once stress is likely to be driving decisions
   - C) To reduce brokerage
   - D) To qualify for lower margin
5. Which journal entry helps you improve the most?
   - A) The rupee result only
   - B) The plan, whether you followed it, your emotion, the result and the lesson
   - C) A screenshot of the chart only
   - D) The broker's contract note
6. Win rate 80%, average win ₹1,000, average loss ₹6,000. What is true?
   - A) It is profitable because 80% of trades win
   - B) Expectancy is about −₹400 per trade, so it loses money on average
   - C) Expectancy is about +₹800
   - D) Expectancy cannot be computed
7. A position behaves like one Nifty future (notional about ₹16.7 lakh). About how much does it change for a 1% index move?
   - A) ₹1,670
   - B) ₹16,700
   - C) ₹1.5 lakh
   - D) ₹167
8. After three losses in a row, which response fits a pre-committed rulebook?
   - A) Double the size to recover
   - B) Pause and reduce size, or stop for the day, as the rulebook says
   - C) Switch strategy mid-session
   - D) Remove the exit level

## Module 7: Paper trading, backtesting and the capstone (Week 12)

By the end of Week 12 you hold a tested two-strategy playbook, a journal of paper trades and a signed-off go-live checklist. Week 12 starts the paper-trading phase; plan to keep paper trading beyond it until every gate below is met.

**Paper trading, done properly**

- Use live mid-prices at the moment you decide, not the best price in hindsight. Subtract realistic brokerage, STT, exchange charges and slippage of one or two ticks per leg.
- A spreadsheet is enough. Simulators such as the [Opstra simulator](https://opstra.definedgesecurities.com/) or TradingView's replay and strategy tester can help, but they do not replace the journal.
- Trade your rulebook, including the daily loss limit and the pause after losses. Paper trades that ignore the rules teach nothing.

**Backtesting, and its limits**

- Platforms such as StockMock, AlgoTest and Opstra PRO test multi-leg strategies on historical option data. Check each one's data coverage, cost and how it models slippage and charges ([Strike Money's comparison](https://www.strike.money/reviews/definedge-opstra-alternatives)).
- Test across calm, volatile, trending and event-heavy periods. A strategy that only works in one regime is a bet on that regime.
- Hold some history back as out-of-sample data. Keep rules few and simple, since every extra tweak raises the risk of fitting noise.
- Remember that rules changed: lot sizes, weekly expiries and STT differ from earlier years, so old results need adjusting.

**Go-live checklist**

All of these must be true before one rupee of real capital goes in.

- [ ] At least 40 paper trades logged, across at least two different volatility conditions
- [ ] Plan adherence of at least 90% in the journal
- [ ] Positive expectancy after costs on the paper results
- [ ] Worst paper drawdown within what your rulebook allows
- [ ] All six quizzes passed at 80% or better, and the capstone quiz passed
- [ ] Rulebook written and signed with a date
- [ ] Margin and charges verified on your broker's calculators
- [ ] Trading capital is money you can lose entirely without changing your life
- [ ] Decision made to start with one lot and defined-risk strategies only, for at least the first three months

**Capstone deliverables**

1. The rulebook from Module 6.
2. A two-strategy playbook: one directional and one range-bound. For each, give the market conditions, the entry rules, the exit and stop rules, the sizing, the IV filter and the paper-trade results.
3. A journal of at least 20 paper trades by the end of Week 12 (40 before go-live).
4. A one-page post-mortem: your three best and three worst trades, what the data says about your edge, and what you will change.

**Watch and read**

| Resource | Why now | Time |
| --- | --- | --- |
| [Opstra tutorial playlist](https://www.youtube.com/playlist?list=PLlPE6keXfCzqUeb0Tn3kJRKPtREhs68z_) | Simulator and strategy-builder practice | About 1.5 h |
| [Varsity: Trading Systems module](https://zerodha.com/varsity/module/trading-systems/) | Optional and advanced: pair trading, statistical arbitrage, calendar spreads and momentum systems; skim to see how systematic rules are written and tested | About 3 h |
| [Unfluke: how strategy backtesting works](https://unfluke.in/blog/backtesting) | A worked explanation of a backtester's rules and limits | About 0.5 h |
| [SEBI study on individual F&O trader profitability, FY25 to FY26](https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1787233506209.pdf) | Read the executive summary and the sections on transaction costs and on loss-makers | About 1 h |

**Capstone quiz** (10 questions, pass mark 8/10)

1. You buy the 25,900 CE at ₹120. What is the break-even at expiry?
   - A) 25,780
   - B) 25,900
   - C) 26,020
   - D) 26,120
2. What is the Greek profile of a short iron condor?
   - A) Long gamma, long theta
   - B) Short gamma, positive theta
   - C) Long vega, negative theta
   - D) Large positive delta
3. Which index has weekly options that expire on Thursday on BSE?
   - A) Nifty 50
   - B) Bank Nifty
   - C) Sensex
   - D) Nifty Next 50
4. PCR (OI) is 1.4. What is the usual reading?
   - A) More put OI than call OI, usually read as supportive
   - B) More call OI than put OI, read as capping
   - C) A guaranteed rally
   - D) Options are cheap
5. An iron condor has 100-point wings and a net credit of 37. What is the maximum loss per lot of 65?
   - A) ₹2,405
   - B) ₹4,095
   - C) ₹6,500
   - D) Unlimited
6. IV percentile is 10 and you expect a large move after an announcement, direction unknown. Which fits best?
   - A) Long straddle or strangle
   - B) Short straddle
   - C) Iron condor
   - D) Bull put spread
7. What is the STT on the sell side of option premium from 1 April 2026?
   - A) 0.0625%
   - B) 0.10%
   - C) 0.15%
   - D) 0.50%
8. Which is NOT a sensible go-live gate?
   - A) At least 40 logged paper trades
   - B) Positive expectancy after costs
   - C) Profits in your last five trades
   - D) Plan adherence of at least 90%
9. Why start live trading with defined-risk strategies only?
   - A) They never lose
   - B) The maximum loss is known before entry and margin is lower
   - C) They have no brokerage
   - D) They are exempt from tax
10. You hold an in-the-money single-stock call into expiry. What is the most likely consequence?
    - A) It is cash settled automatically with no further action
    - B) It settles by physical delivery, so you may need funds or margin for the shares
    - C) It expires worthless
    - D) It rolls to next month automatically

## Quiz answer keys

Take each quiz closed-book first. Then use the key, and re-read the chapters behind every miss. Log your scores here.

| Quiz | Pass mark | Score | Date taken | Chapters re-read |
| --- | --- | --- | --- | --- |
| 1. Foundations | 8/10 |  |  |  |
| 2. Pricing and Greeks | 8/10 |  |  |  |
| 3. Indian market mechanics | 8/10 |  |  |  |
| 4. Tools for trade setups | 8/10 |  |  |  |
| 5. Strategies | 8/10 |  |  |  |
| 6. Risk and psychology | 7/8 |  |  |  |
| Capstone | 8/10 |  |  |  |

**Quiz 1: Foundations**

| Q | Answer | Why |
| --- | --- | --- |
| 1 | B | The buyer pays the premium to the seller, who also posts margin. |
| 2 | C | A put buyer can lose at most the premium paid times the lot. |
| 3 | C | A call is out of the money when the strike is above spot. |
| 4 | A | Intrinsic value is 200; minus the 110 premium is 90; times 65 is ₹5,850. |
| 5 | C | Strike 25,800 plus premium 110 is 25,910. |
| 6 | B | The put is 200 in the money; the 80 premium offsets part of it: (80 − 200) × 65 = −₹7,800. |
| 7 | C | A short call has no cap on the loss as the index rises. |
| 8 | B | Index options are cash settled. |
| 9 | B | A European-style option can be exercised only at expiry. |
| 10 | A | A put is in the money when spot is below the strike. |

**Quiz 2: Pricing and the Greeks**

| Q | Answer | Why |
| --- | --- | --- |
| 1 | A | Intrinsic value is 25,700 − 25,500 = 200, so time value is 260 − 200 = ₹60. |
| 2 | A | An ATM option has a delta of about 0.5. |
| 3 | A | 0.5 × 40 = ₹20 per unit, times 65 = ₹1,300. |
| 4 | C | Theta measures time decay. |
| 5 | B | Net sellers earn theta; buyers pay it. |
| 6 | C | Gamma peaks for at-the-money options close to expiry. |
| 7 | B | Vega is the change in premium per 1 percentage point change in IV. |
| 8 | B | IV falls after the event and the index is flat, so the premium drops (an IV crush). |
| 9 | B | A put's delta lies between −1 and 0. |
| 10 | A | High IV percentile means IV is high relative to its own past year. |

**Quiz 3: Indian market mechanics**

| Q | Answer | Why |
| --- | --- | --- |
| 1 | C | The Nifty lot is 65 from the January 2026 series. |
| 2 | C | Bank Nifty has no weekly series; monthly is the shortest. |
| 3 | B | Nifty weekly options expire on Tuesday. |
| 4 | B | Option buyers pay the full premium upfront. |
| 5 | C | SEBI set ₹15 lakh as the minimum contract value at introduction. |
| 6 | C | STT on the option sell side is 0.15% of premium from 1 April 2026. |
| 7 | C | 0.15% of ₹6,500 is ₹9.75, rounded to about ₹10. |
| 8 | B | F&O income is generally non-speculative business income. |
| 9 | B | Single-stock options settle by physical delivery. |
| 10 | B | NISM Series VIII is mandated for brokerage staff; it is optional for you. |

**Quiz 4: Tools for trade setups**

| Q | Answer | Why |
| --- | --- | --- |
| 1 | A | Rising price with rising OI is long buildup. |
| 2 | B | Rising price with falling OI is short covering. |
| 3 | A | The highest put OI below spot is read as support. |
| 4 | A | PCR is put OI divided by call OI. |
| 5 | B | Max pain is the expiry price with the smallest total payout to option holders. |
| 6 | B | The last down-close candle before a close above the swing high. |
| 7 | B | A close through the far side breaks the block; it becomes a breaker block. |
| 8 | A | A straddle's price roughly equals the market-implied move. |
| 9 | B | High IV favours selling premium, and a spread keeps risk defined. |
| 10 | B | Smart Money Concepts have no official rulebook, tools differ and blocks often fail. |

**Quiz 5: Strategies**

| Q | Answer | Why |
| --- | --- | --- |
| 1 | A | The most you can lose is the net debit paid. |
| 2 | B | 25,700 + (160 − 75) = 25,785. |
| 3 | B | (200 − 45) × 65 = ₹10,075. |
| 4 | B | Maximum loss of ₹10,075 against a maximum profit of ₹2,925 needs about a 78% win rate to break even. |
| 5 | B | An iron condor earns when the index stays between the short strikes. |
| 6 | B | A long straddle loses to theta and falling IV when the index stays flat. |
| 7 | A | Buying the hedge first keeps the margin for the short leg low. |
| 8 | C | A short strangle has open-ended risk. |
| 9 | B | A bear call spread sells rich premium with defined risk. |
| 10 | B | The last part of the profit is small compared with gamma risk near expiry. |

**Module 5 strategy drill: model answers**

1. A bull put spread with the short strike below nearby support or a bullish order block: rich premium and defined risk.
2. A long straddle or strangle, or a debit spread if you have a lean. IV is cheap, but a flat outcome loses to theta, so size small.
3. An iron condor with short strikes outside the expected range and the OI walls. Falling VIX and high IV percentile favour selling.
4. A bear put spread. Cheap IV makes the bought leg inexpensive, and risk is defined.
5. Use an index option, or a spread you will close or roll before expiry. Do not hold an in-the-money stock option into expiry.

**Quiz 6: Risk and psychology**

| Q | Answer | Why |
| --- | --- | --- |
| 1 | A | ₹4,000 ÷ ₹1,600 = 2.5, rounded down to 2 lots. |
| 2 | A | 0.4 × 6,000 − 0.6 × 2,500 = 2,400 − 1,500 = +₹900. |
| 3 | A | Revenge trading is rushing back in, often bigger, to recover a loss. |
| 4 | B | A loss limit ends decisions made under stress. |
| 5 | B | Plan, adherence, emotion, result and lesson show what to fix. |
| 6 | B | 0.8 × 1,000 − 0.2 × 6,000 = −₹400. |
| 7 | B | 1% of ₹16.7 lakh is about ₹16,700. |
| 8 | B | Follow the pre-committed pause or size reduction. |

**Capstone quiz**

| Q | Answer | Why |
| --- | --- | --- |
| 1 | C | 25,900 + 120 = 26,020. |
| 2 | B | A short condor is short gamma, collects theta and is short vega. |
| 3 | C | Sensex weekly options expire on Thursday. |
| 4 | A | PCR above 1 means more put OI, usually read as supportive. |
| 5 | B | (100 − 37) × 65 = ₹4,095. |
| 6 | A | Low IV and an expected large move favour buying a straddle or strangle. |
| 7 | C | 0.15% from 1 April 2026. |
| 8 | C | Recent winners say nothing about edge; the other three are measurable gates. |
| 9 | B | Defined risk caps the loss and lowers margin. |
| 10 | B | Physical settlement can leave you owing shares or cash for them. |

## Resource library and sources

This is the consolidated index of everything used in the program, grouped by need. Figures and rules are as of 15 December 2026. Lot sizes, expiry days, margins and STT are revised by NSE, BSE and SEBI from time to time, so re-check the primary source before you trade.

**Where to go for what**

| Need | Start here | Notes |
| --- | --- | --- |
| A free, structured options course | [Zerodha Varsity: Options Theory](https://zerodha.com/varsity/module/option-theory/) (25 chapters) and [Option Strategies](https://zerodha.com/varsity/module/option-strategies/) (14 chapters) | Hindi versions are linked from the [module list](https://zerodha.com/varsity/modules/) |
| Video courses | [Sensibull free courses](https://web.sensibull.com/learn-options-trading), [Varsity options videos](https://zerodha.com/varsity/module/options-trading/), [Quantsapp video library](https://www.quantsapp.com/learn/videos), [Opstra tutorials](https://www.youtube.com/playlist?list=PLlPE6keXfCzqUeb0Tn3kJRKPtREhs68z_) | Sensibull and Varsity are the best first stops |
| Live option chain, OI and PCR | [Quantsapp](https://www.quantsapp.com/open-interest), [NiftyTrader](https://www.niftytrader.in/nse-option-chain), [Sensibull](https://sensibull.com/) | Compare the same strike across two tools to learn their quirks |
| Strategy builder and payoff curves | [Sensibull strategy builder](https://web.sensibull.com/option-strategy-builder), [Opstra](https://opstra.definedgesecurities.com/) | Sensibull also has [strategy explainers](https://web.sensibull.com/learn-options-strategies) |
| Order blocks and Smart Money Concepts | [Unfluke guide](https://unfluke.in/blog/order-blocks-smc-guide) and [scanner](https://unfluke.in/in/smart-money/order-blocks), [OrderBlock](https://order-block.com/), [JustTicks](https://justticks.in/smc-screener), [Flux Charts on TradingView](https://www.tradingview.com/script/u9srNn0o-Order-Blocks-Screener-Flux-Charts/), [Chartink scan](https://chartink.com/screener/copy-daily-order-block) | Definitions differ between tools; verify on your own chart |
| Backtesting | [Opstra PRO](https://opstra.definedgesecurities.com/), [Unfluke backtesting](https://unfluke.in/blog/backtesting), StockMock and AlgoTest (see [Strike Money's comparison](https://www.strike.money/reviews/definedge-opstra-alternatives)) | Model costs and slippage; hold out data |
| Contract specifications and rules | [NSE lot-size circular](https://nsearchives.nseindia.com/content/circulars/FAOP70616.pdf), [Dhan expiry calendar](https://dhan.co/fno-expiry-calendar/), [Zerodha STT page](https://support.zerodha.com/category/account-opening/resident-individual/ri-charges/articles/how-is-the-securities-transaction-tax-stt-calculated) | Prefer the exchange circular over any summary |
| Margins and costs | [Varsity margin chapter](https://zerodha.com/varsity/chapter/margin-m2m/), [margin calculator chapter](https://zerodha.com/varsity/chapter/margin-calculator-part-1/), [Zerodha brokerage calculator](https://zerodha.com/brokerage-calculator) | Use your own broker's calculator for real numbers |
| Tax | [Varsity: Markets and Taxation](https://zerodha.com/varsity/module/markets-and-taxation/) | Confirm with a chartered accountant |
| Risk and psychology | [Varsity: Risk Management and Trading Psychology](https://zerodha.com/varsity/module/risk-management/) and [Innerworth](https://zerodha.com/varsity/module/innerworth/) | Pair with your own journal |
| Certification | [NISM Series VIII: Equity Derivatives](https://www.nism.ac.in/equity-derivatives/) | Optional; fee ₹1,500 plus charges |
| Investor protection | [SEBI Investor](https://investor.sebi.gov.in/) and its [video modules](https://investor.sebi.gov.in/inv_aware_edu_videos.html) | Fake trading apps, dabba trading, tips scams |
| International explainers | [TradingBlock free course](https://www.tradingblock.com/options-trading-course), [Option Alpha](https://optionalpha.com/strategies/iron-condor), [Investopedia](https://www.investopedia.com/terms/i/ironcondor.asp), [Schwab on IV percentiles](https://www.schwab.com/learn/story/using-implied-volatility-percentiles) | US examples, same mechanics |

**How to keep this program current.** Each quarter, re-check lot sizes and expiry days against the latest NSE and BSE circulars, STT against your broker's charges page, and the SEBI study cited in the Foundations module against any newer release. Update the contract card from Module 3 and re-run any backtest affected by the change.

**Sources**

Opened and read in full or in part:

- [Zerodha Varsity: module list](https://zerodha.com/varsity/modules/), and the module pages for [Options Theory](https://zerodha.com/varsity/module/option-theory/), [Option Strategies](https://zerodha.com/varsity/module/option-strategies/), [Risk Management](https://zerodha.com/varsity/module/risk-management/), [Markets and Taxation](https://zerodha.com/varsity/module/markets-and-taxation/) and [Trading Systems](https://zerodha.com/varsity/module/trading-systems/), used for chapter titles and links
- [Unfluke: order blocks guide](https://unfluke.in/blog/order-blocks-smc-guide) and [Unfluke: backtesting](https://unfluke.in/blog/backtesting)
- [SEBI: Profitability of Individual Traders in the Equity Derivatives Segment, FY25 to FY26](https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1787233506209.pdf) (contents pages only; read its executive summary yourself)

Read as search excerpts, so verify before relying on them:

- [NSE circular: revision in market lot of derivative contracts on indices](https://nsearchives.nseindia.com/content/circulars/FAOP70616.pdf)
- [Dhan F&O expiry calendar](https://dhan.co/fno-expiry-calendar/) and [ICICI Direct: revised expiry days](https://www.icicidirect.com/futures-and-options/articles/revised-expiry-days-for-nse-futures-and-options)
- [Univest: SEBI F&O rules 2026](https://univest.in/blogs/sebi-fo-rules-2026-lot-size-weekly-expiry-margin-stt-changes) and [QuantPower: SEBI rules for option trading](https://quantpower.tech/sebi-rules-algo-trading)
- [Zerodha support: STT](https://support.zerodha.com/category/account-opening/resident-individual/ri-charges/articles/how-is-the-securities-transaction-tax-stt-calculated) and [ICICI Direct: STT changes in Budget 2026](https://www.icicidirect.com/futures-and-options/articles/stt-changes-in-budget-2026-what-f-o-traders-need-to-know)
- [Zerodha: calendar spread margin benefit removal](https://zerodha.com/z-connect/updates/removal-of-calendar-spread-margin-benefit-for-single-stock-derivatives-on-expiry-day-from-may-5-2026)
- [NISM: Equity Derivatives examination](https://www.nism.ac.in/equity-derivatives/) and [its FAQ](https://www.nism.ac.in/frequently-asked-questions-equity-derivatives-certification-examination/)
- [SEBI-study summary, FY22 to FY24](https://aibi.org.in/Sebipr/Updated_SEBI_Study_Reveals_93_percentage_of_Individual_Traders_Incurred_Losses_in_Equity_F&O_between_FY22_and_FY24.pdf)
- [Quantsapp: open interest data](https://www.quantsapp.com/open-interest), [how to read an option chain](https://www.quantsapp.com/learn/how-to-read-option-chain) and [IV rank tutorials](https://www.quantsapp.com/learn/videos/implied-volatility-ivr-ivp)
- [Sensibull](https://sensibull.com/), [Sensibull learn pages](https://web.sensibull.com/learn-options-trading) and [strategy builder](https://web.sensibull.com/option-strategy-builder)
- [Opstra](https://opstra.definedgesecurities.com/) and [Strike Money's Opstra alternatives](https://www.strike.money/reviews/definedge-opstra-alternatives)
- [Varsity: Iron Condor](https://zerodha.com/varsity/chapter/iron-condor/), [margin and M2M](https://zerodha.com/varsity/chapter/margin-m2m/) and [calendar spread margin](https://zerodha.com/varsity/chapter/margin-calculator-part-1/) chapters
- [QuantFlo: iron condor strategy in India](https://quantflo.com/iron-condor-strategy-india), [Religare: India VIX and IV](https://www.religareonline.com/blog/how-to-use-india-vix-and-implied-volatility-before-buying-or-selling-options/), [Schwab: IV percentiles](https://www.schwab.com/learn/story/using-implied-volatility-percentiles)
- [SEBI Investor](https://investor.sebi.gov.in/) and [its video modules](https://investor.sebi.gov.in/inv_aware_edu_videos.html)

The video links point to playlists, courses and channel pages whose existence I confirmed; I did not watch them, so preview the first few minutes of each before committing the time.
