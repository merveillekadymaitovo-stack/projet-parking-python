"""
Module de test : test_service
=============================
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Vérifie la création d’un service client (livraison, entretien, maintenance).
"""

from model.service import Service


def test_creation_service():
    """Cas nominal — Création d’un service avec des attributs valides."""
    # Given / When
    service = Service("2025-01-01", "2025-01-02", "Livraison effectuée")

    # Then
    assert service.dateDemande == "2025-01-01"
    assert service.dateService == "2025-01-02"
    assert service.rapport == "Livraison effectuée"
