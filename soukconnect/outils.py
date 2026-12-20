"""Fonctions utilitaires de SoukConnect (montants et prix en dirhams)."""

from decimal import ROUND_HALF_UP, Decimal

CENTIME = Decimal("0.01")


def arrondir(montant: Decimal) -> Decimal:
    """Arrondit un montant au centime le plus proche (arrondi commercial)."""
    return montant.quantize(CENTIME, rounding=ROUND_HALF_UP)


def formater_prix(montant: Decimal) -> str:
    """Formate un montant en dirhams, par exemple Decimal("1249.5") -> "1 249,50 DH"."""
    texte = f"{arrondir(montant):,.2f}"
    texte = texte.replace(",", " ").replace(".", ",")
    return f"{texte} DH"
