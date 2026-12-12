\# Project Notes – Intelligent Trade Reconciliation



\## 1. Life of a trade



1\. \*\*Order\*\* – A client asks UBS to buy or sell something (for example, buy 1,000 Infosys shares).

2\. \*\*Execution\*\* – A UBS trader buys the shares on the stock exchange from a seller. This is the trade.

3\. \*\*Booking (capture)\*\* – The trade is recorded in UBS's system: what, how much, price, counterparty, dates.

4\. \*\*Confirmation\*\* – UBS sends the trade details to the counterparty, and they send theirs back. Both check that they agree.

5\. \*\*Reconciliation\*\* – UBS's record and the counterparty's record are compared. If they match, fine. If not, it is a \*\*break\*\*, and someone must find out why and fix it. \*\*This is where my project works.\*\*

6\. \*\*Settlement\*\* – On the settlement date (T+1 or T+2), the shares move to the buyer and the money moves to the seller. If something is wrong, settlement \*\*fails\*\*, which causes penalties.

7\. \*\*Reporting\*\* – The trade appears in client statements, risk reports and regulatory reports.



Steps 3 to 7 are called \*\*operations\*\* (middle and back office). Traders and bankers are the \*\*front office\*\*.



\## 2. Trade record fields



| Field | Meaning | Example |

| --- | --- | --- |

| trade\_id | Unique ID of the trade | T000123 |

| security | What was traded (share, bond) | INFY |

| side | BUY or SELL | BUY |

| quantity | Number of units | 1000 |

| price | Price per unit | 1500.00 |

| amount | quantity × price | 1500000.00 |

| currency | Currency of the trade | INR |

| counterparty | The other side of the trade | BROKER\_A |

| trade\_date | Date the trade was agreed | 2026-12-10 |

| settlement\_date | Date money and securities change hands | 2026-12-12 |



Both the internal (UBS) file and the counterparty file have the same fields.



\## 3. Break types



| Break type | What it means |

| --- | --- |

| Quantity mismatch | Both have the trade, but quantity differs |

| Price mismatch | Both have the trade, but price differs |

| Amount mismatch | Both have the trade, but total amount differs |

| Date mismatch | Trade date or settlement date differs |

| Missing on internal side | Counterparty has the trade, UBS does not |

| Missing on counterparty side | UBS has the trade, counterparty does not |

| Duplicate | The same trade appears twice on one side |



\## 4. Matching rules (first version)



\- \*\*Exact match\*\*: same trade\_id and all fields equal → matched.

\- \*\*Tolerance match\*\*: same trade\_id, amount differs by less than 0.01% or date differs by 1 day → matched with warning.

\- \*\*No trade\_id match\*\*: try matching on counterparty + security + quantity + trade\_date.

\- Anything else → break.



\## 5. Priority rules (first version)



Higher priority when:

\- Amount is large

\- Break is old (days since trade\_date)

\- Type is "missing" rather than a small difference

\- Counterparty has many past breaks



\## 6. Words



\- \*\*Counterparty\*\* – the other side of the trade.

\- \*\*Break / exception\*\* – a mismatch that needs a human.

\- \*\*T+1 / T+2\*\* – settlement one or two days after trade date.

\- \*\*STP (Straight-Through Processing)\*\* – a trade that goes through with no human touch; the goal of operations technology.

