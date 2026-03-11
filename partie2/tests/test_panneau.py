import pytest
from model.panneau_affichage import PanneauAffichage

def test_panneau_affichage():
    panneau = PanneauAffichage("P1", "Entrée")
    panneau.afficher(10)
    assert panneau.nb_places_affichees == 10
