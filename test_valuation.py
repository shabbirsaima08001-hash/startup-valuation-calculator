"""Simple tests. Run:  python test_valuation.py   (or: python -m pytest)"""
import math
from valuation import required_multiple, vc_method


def test_required_multiple():
    assert math.isclose(required_multiple(0.40, 5), 1.4 ** 5)


def test_investor_reaches_target_return():
    r = vc_method(100e6, 2e6, 0.40, 5, 0.40)
    assert math.isclose(r["moic"], r["required_multiple"], rel_tol=1e-9)   # MOIC equals the target multiple


def test_pre_money_is_post_money_minus_investment():
    r = vc_method(100e6, 2e6, 0.40, 5, 0.0)
    assert math.isclose(r["pre_money"], r["post_money"] - 2e6)


def test_more_dilution_means_lower_valuation():
    low = vc_method(100e6, 2e6, 0.40, 5, 0.2)["post_money"]
    high = vc_method(100e6, 2e6, 0.40, 5, 0.5)["post_money"]
    assert high < low


def test_bad_input_raises():
    try:
        vc_method(-1, 2e6, 0.4, 5)
    except ValueError:
        return
    raise AssertionError("should raise ValueError")


if __name__ == "__main__":
    for t in [test_required_multiple, test_investor_reaches_target_return,
              test_pre_money_is_post_money_minus_investment,
              test_more_dilution_means_lower_valuation, test_bad_input_raises]:
        t(); print("OK ", t.__name__)
