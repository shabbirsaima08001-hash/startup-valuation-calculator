# Startup Valuation Calculator (VC Method)

A Python tool that answers a key venture capital question: **"How much is this startup worth today, if I want a target return?"**

It uses the **VC method**, a common way to value early-stage startups that have no profit yet.

## How the VC method works
1. **Exit value:** estimate what the company can be sold for in N years.
2. **Required multiple:** `(1 + target IRR) ^ years`. Example: 40% IRR for 5 years = 5.38x.
3. **Post-money value today:** `exit value x (1 - dilution) / required multiple`.
   Dilution is the share we lose when the startup raises more money later.
4. **Pre-money value:** `post-money value - investment`.

## Example result
Exit value 100M EUR in 5 years, investment 2M EUR, target IRR 40%, future dilution 40%:

| Result | Value |
|---|---|
| Required multiple | 5.38x |
| Post-money value | 11.16M EUR |
| Pre-money value | 9.16M EUR |
| Ownership today | 17.9% |
| Ownership at exit | 10.8% |

The tool also prints a **sensitivity table**. It shows how the value changes with different exit values and target IRRs.

## Tools
Python 3 (no extra packages)

## How to run
```bash
python valuation.py          # runs the example and prints the table
python test_valuation.py     # runs the tests
```
You can change the numbers at the bottom of `valuation.py`.

## What I practised
- IRR, MOIC, pre-money and post-money (ideas from my Financial Mathematics and Finance courses)
- Dilution and ownership
- Writing small functions with input checks and unit tests

## Limits (important)
- The result depends a lot on the exit value, and the exit value is a guess.
- It is a simple model. Real investors also use comparable companies and other methods.
- The example data is **fake**.

## Ideas to improve
- Add a Streamlit page with sliders
- Add a second method (revenue multiple)
- Add a chart of the sensitivity table
