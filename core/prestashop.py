"""Ce que les boutiques PrestaShop écrivent toutes de la même façon dans leurs pages."""
import re


def vente_fermee(page):
    """Boutique en mode catalogue (26/12/2026, Aromaticulture) : les prix restent affichés, mais rien ne s'achète.
    Deux signes ensemble : « "is_catalog":true » dans les réglages de la page ET aucun bouton d'ajout au panier. Le champ
    « available_for_order » reste à 1 et trompe. Un seul des deux signes ne suffit pas : une page sans bouton peut être une
    simple rupture, et un thème peut garder le réglage tout en vendant."""
    catalogue = re.search(r'"is_catalog"\s*:\s*true', page or "")
    bouton = re.search(r'data-button-action="add-to-cart"|class="[^"]*\badd-to-cart\b[^"]*"[^>]*type="submit"|name="add"', page or "")
    return bool(catalogue and not bouton)
