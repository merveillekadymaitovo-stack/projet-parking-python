"""
Module de test : test_contrat
=============================
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Vérifie la gestion des contrats (abonnement ou service).
"""

from model.contrat import Contrat


def test_creation_contrat():
    """Cas nominal — Création d’un contrat avec période de validité."""
    # Given / When
    contrat = Contrat("2025-01-01", "2025-12-31")

    # Then
    assert contrat.dateDebut == "2025-01-01"
    assert contrat.dateFin == "2025-12-31"


def test_rompre_contrat():
    """Cas limite — Résiliation du contrat."""
    # Given
    contrat = Contrat("2025-01-01", "2025-12-31")
    contrat.estEnCours = True

    # When
    contrat.rompre_contrat()

    # Then
    assert contrat.estEnCours is False
