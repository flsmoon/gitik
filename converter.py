"""Королевский обменник волшебных валют."""
from rates import RATES
def to_crowns(amount, code):
    """Перевести сумму в валюте code в королевские короны."""
    return amount * RATES[code]
def from_crowns(amount, code):
    """Перевести короны в валюту code."""
    return amount / RATES[code]
