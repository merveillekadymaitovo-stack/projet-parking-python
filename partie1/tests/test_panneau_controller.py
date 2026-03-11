# tests/test_panneau_controller.py

import pytest
from model.panneau_affichage import PanneauAffichage
from controller.panneau_controller import PanneauController


def test_panneau_update_simple():
    """Test basique : mise à jour du nombre de places affichées."""
    
    panneau = PanneauAffichage("PAN-1", "Accès 1")
    ctrl = PanneauController(panneau)

    ctrl.mettre_a_jour(18)

    assert panneau.nb_places_affichees == 18
    assert ctrl.get_places_affichees() == 18


def test_panneau_update_multiple():
    """Vérifie que plusieurs mises à jour successives fonctionnent."""
    
    panneau = PanneauAffichage("PAN-2", "Accès Principal")
    ctrl = PanneauController(panneau)

    ctrl.mettre_a_jour(20)
    assert panneau.nb_places_affichees == 20

    ctrl.mettre_a_jour(9)
    assert panneau.nb_places_affichees == 9

    ctrl.mettre_a_jour(0)
    assert panneau.nb_places_affichees == 0


def test_panneau_display_text_output(capsys):
    """
    Vérifie que la méthode d'affichage écrit bien dans stdout.
    (Ton modèle affiche un print → on capture la sortie.)
    """
    
    panneau = PanneauAffichage("PAN-3", "Accès Nord")
    ctrl = PanneauController(panneau)

    ctrl.mettre_a_jour(12)

    captured = capsys.readouterr()
    assert "12 place(s) disponible(s)" in captured.out
