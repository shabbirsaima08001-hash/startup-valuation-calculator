"""Startup Valuation Calculator (VC Method)
How much is a startup worth TODAY, if a VC wants a target return?

The VC method in 4 steps:
1. Estimate the exit value (what the company can be sold for in N years).
2. Find the required multiple: (1 + target IRR) ** years.
3. Post-money value today = exit value x retention / required multiple.
   (retention = the share we keep after future funding rounds dilute us)
4. Pre-money value = post-money value - investment.
"""


def required_multiple(target_irr: float, years: float) -> float:
    """Money multiple needed to reach the target IRR. Example: 40% for 5 years = 5.38x."""
    return (1 + target_irr) ** years


def vc_method(exit_value, investment, target_irr, years, dilution=0.0):
    """Returns a dictionary with the main results. All money in the same unit (e.g. EUR).
    dilution = share lost in future rounds (0.4 means we keep 60%)."""
    if exit_value <= 0 or investment <= 0 or years <= 0:
        raise ValueError("exit_value, investment and years must be positive")
    if not 0 <= dilution < 1:
        raise ValueError("dilution must be between 0 and 1 (example: 0.4 for 40%)")

    retention = 1 - dilution
    multiple = required_multiple(target_irr, years)
    post_money = exit_value * retention / multiple
    pre_money = post_money - investment
    ownership_today = investment / post_money
    ownership_at_exit = ownership_today * retention
    proceeds = ownership_at_exit * exit_value
    return {
        "required_multiple": multiple,
        "post_money": post_money,
        "pre_money": pre_money,
        "ownership_today": ownership_today,
        "ownership_at_exit": ownership_at_exit,
        "exit_proceeds": proceeds,
        "moic": proceeds / investment,
    }


def sensitivity_table(exit_values, irrs, investment, years, dilution):
    """Pre-money value for different exit values and target IRRs."""
    table = {}
    for ev in exit_values:
        table[ev] = {irr: vc_method(ev, investment, irr, years, dilution)["pre_money"] for irr in irrs}
    return table


def money(x: float) -> str:
    return f"EUR {x / 1e6:,.2f}M"


if __name__ == "__main__":
    # Example (fake startup): exit in 5 years for 100M, we invest 2M, want 40% IRR, expect 40% dilution
    EXIT, INVEST, IRR, YEARS, DIL = 100e6, 2e6, 0.40, 5, 0.40
    r = vc_method(EXIT, INVEST, IRR, YEARS, DIL)

    print("=" * 52)
    print("STARTUP VALUATION (VC METHOD)")
    print("=" * 52)
    print(f"Expected exit value : {money(EXIT)} in {YEARS} years")
    print(f"Investment          : {money(INVEST)}")
    print(f"Target IRR          : {IRR:.0%}   Future dilution: {DIL:.0%}")
    print("-" * 52)
    print(f"Required multiple   : {r['required_multiple']:.2f}x")
    print(f"Post-money value    : {money(r['post_money'])}")
    print(f"Pre-money value     : {money(r['pre_money'])}")
    print(f"Ownership today     : {r['ownership_today']:.1%}")
    print(f"Ownership at exit   : {r['ownership_at_exit']:.1%}")
    print(f"MOIC at exit        : {r['moic']:.2f}x")
    print("-" * 52)

    irrs = [0.30, 0.40, 0.50]
    exits = [50e6, 100e6, 200e6]
    print("Pre-money value (EUR M) for different exit values and target IRRs")
    print("Exit value".ljust(12) + "".join(f"IRR {i:.0%}".rjust(12) for i in irrs))
    for ev, row in sensitivity_table(exits, irrs, INVEST, YEARS, DIL).items():
        print(f"{ev / 1e6:>6.0f}M".ljust(12) + "".join(f"{row[i] / 1e6:>12.2f}" for i in irrs))
