"""Unit economics. Deterministic: the language model never computes money itself.

All amounts are in the currency of `price_gross`. `price_gross` is what the
customer sees, VAT included.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Offer:
    price_gross: float          # shelf price, VAT included
    vat_rate: float             # 0.20 for Austria
    landed_cost: float          # product + shipping + duty, per order
    payment_fixed: float = 0.0  # fixed payment cost per order
    payment_pct: float = 0.0    # share of price_gross
    platform_pct: float = 0.02  # Shopify third-party gateway fee on Basic
    refund_rate: float = 0.05   # share of orders refunded; goods assumed lost
    ad_location_fee: float = 0.0  # Meta fee on spend: 0.05 in Austria


def net_revenue(o: Offer) -> float:
    return o.price_gross / (1 + o.vat_rate)


def contribution_before_ads(o: Offer) -> float:
    """Expected money left per order before advertising."""
    net = net_revenue(o)
    fees = o.payment_fixed + o.price_gross * (o.payment_pct + o.platform_pct)
    return net - o.landed_cost - fees - o.refund_rate * net


def breakeven_cpa(o: Offer) -> float:
    """Highest cost per purchase, as Ads Manager reports it, with zero loss."""
    return contribution_before_ads(o) / (1 + o.ad_location_fee)


def breakeven_roas(o: Offer) -> float:
    """Break-even ROAS on gross revenue, which is what Meta usually reports."""
    cpa = breakeven_cpa(o)
    return float("inf") if cpa <= 0 else o.price_gross / cpa


def profit_per_order(o: Offer, cpa: float) -> float:
    return contribution_before_ads(o) - cpa * (1 + o.ad_location_fee)


def gate(o: Offer, expected_cpa: float, min_profit: float) -> tuple[bool, str]:
    """Hard product gate. Run it before any page or video is made."""
    p = profit_per_order(o, expected_cpa)
    ok = p >= min_profit
    return ok, (
        f"profit/order {p:.2f} at CPA {expected_cpa:.2f}; "
        f"break-even CPA {breakeven_cpa(o):.2f}, break-even ROAS {breakeven_roas(o):.2f}"
    )


def monthly_profit(o: Offer, ad_spend: float, cpa: float, fixed_costs: float) -> dict:
    """Ad spend excludes the location fee; the fee is charged on top."""
    orders = ad_spend / cpa
    profit = (
        orders * contribution_before_ads(o)
        - ad_spend * (1 + o.ad_location_fee)
        - fixed_costs
    )
    return {"orders": orders, "profit": profit, "supplier_cash": orders * o.landed_cost}


def extra_item_contribution(o: Offer, discount: float, extra_cost: float) -> float:
    """Money added when a buyer takes one more unit at `discount`.

    Same order: `extra_cost` is the unit without a second shipment.
    Later order: pass the full landed cost, because it ships again.
    No ad cost either way, which is why this is worth so much.
    """
    price = o.price_gross * (1 - discount)
    net = price / (1 + o.vat_rate)
    return net * (1 - o.refund_rate) - extra_cost - price * (o.payment_pct + o.platform_pct)
