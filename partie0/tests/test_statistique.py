"""
Module de test : test_statistique
================================
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Vérifie la consultation et la génération de rapports statistiques.
"""

from model.statistique import Statistique


def test_consulter_statistiques():
    """Cas nominal — Consultation des statistiques actuelles."""
    # Given
    stats = Statistique()

    # When
    result = stats.consulter_statistiques()

    # Then
    assert isinstance(result, str)


def test_editer_statistiques():
    """Cas nominal — Génération d’un rapport statistique."""
    # Given
    stats = Statistique()

    # When
    result = stats.editer_statistiques()

    # Then
    assert isinstance(result, str)
