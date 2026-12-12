"""Королевский обменник волшебных валют."""
from rates import RATES
def to_crowns(amount, code):
    """Перевести сумму в валюте code в королевские короны."""
    return amount * RATES[code]
def from_crowns(amount, code):
    """Перевести короны в валюту code."""
    return amount / RATES[code]
 
 
def convert(amount, src, dst):
    """Перевести сумму из валюты src в валюту dst через короны."""
    return from_crowns(to_crowns(amount, src), dst)
