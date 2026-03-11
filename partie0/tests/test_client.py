"""
Module de test : test_client
============================
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Vérifie le comportement de la classe :class:`Client`
du système DreamPark.

Auteur : Équipe DreamPark
"""

import pytest
from model.client import Client
from model.voiture import Voiture
from model.abonnement import Abonnement


def test_s_abonner():
    """Cas nominal — Un client souscrit un abonnement."""
    # Given
    client = Client("Alice", "Toulouse")
    abo = Abonnement("Premium")

    # When
    client.s_abonner(abo)

    # Then
    assert client.monAbonnement == abo


def test_se_desabonner():
    """Cas nominal — Un client résilie son abonnement."""
    # Given
    client = Client("Bob", "Paris")
    abo = Abonnement("Standard")
    client.s_abonner(abo)

    # When
    client.se_desabonner()

    # Then
    assert client.monAbonnement is None


def test_nouvelle_voiture():
    """Cas nominal — Un client ajoute une voiture à son profil."""
    # Given
    client = Client("Charlie", "Lyon")

    # When
    client.nouvelle_voiture("AB-123-CD", 1.8, 4.0)

    # Then
    assert isinstance(client.maVoiture, Voiture)
    assert client.maVoiture.immatriculation == "AB-123-CD"
