"""
Module de test : test_abonnement
================================
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Vérifie la création et la gestion de la classe :class:`Abonnement`
du système DreamPark.
"""

from model.abonnement import Abonnement


def test_creation_abonnement():
    """Cas nominal — Création d’un abonnement standard inactif."""
    # Given / When
    abo = Abonnement("Standard", False, "2025-01-01", "2025-12-31")

    # Then
    assert abo.label == "Standard"
    assert abo.actif is False
    assert abo.date_debut == "2025-01-01"
    assert abo.date_fin == "2025-12-31"


def test_activation_abonnement():
    """Cas nominal — Activation d’un abonnement."""
    # Given
    abo = Abonnement("Premium", False, "2025-01-01", "2025-12-31")

    # When
    abo.activer()

    # Then
    assert abo.actif is True


def test_desactivation_abonnement():
    """Cas nominal — Désactivation manuelle d’un abonnement."""
    # Given
    abo = Abonnement("Premium", True, "2025-01-01", "2025-12-31")

    # When
    abo.desactiver()

    # Then
    assert abo.actif is False


def test_avantages_standard():
    """Cas nominal — Vérifie les avantages de l’abonnement Standard."""
    # Given
    abo = Abonnement("Standard", True)

    # When
    avantages = abo.avantages()

    # Then
    assert "Stationnement garanti" in avantages


def test_avantages_premium():
    """Cas nominal — Vérifie les avantages de l’abonnement Premium."""
    # Given
    abo = Abonnement("Premium", True)

    # When
    avantages = abo.avantages()

    # Then
    assert "Livraison véhicule" in avantages
    assert "Entretien prioritaire" in avantages


def test_avantages_garanti():
    """Cas limite — Vérifie les avantages du pack Garanti."""
    # Given
    abo = Abonnement("Garanti", True)

    # When
    avantages = abo.avantages()

    # Then
    assert "Réservation automatique" in avantages
    assert "Maintenance incluse" in avantages
