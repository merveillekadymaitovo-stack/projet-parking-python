# tests/test_client.py

import pytest
from model.client import Client, Visiteur, Abonne
from model.service import SERVICES_DISPONIBLES


def test_client_base():
    """Test de création d'un client standard (non abonné)."""
    c = Client("Dupont", "Jean", "0612345678")

    assert c.nom == "Dupont"
    assert c.prenom == "Jean"
    assert c.telephone == "0612345678"
    assert c.est_abonne() is False
    assert "Client(Dupont Jean)" in str(c)


def test_visiteur():
    """Test de création d'un visiteur."""
    v = Visiteur("Martin", "Paul", "0700000000")

    assert isinstance(v, Client)
    assert v.nom == "Martin"
    assert v.prenom == "Paul"
    assert v.est_abonne() is False
    assert "Client(Martin Paul)" in str(v)


def test_visiteur_defaut():
    """Un visiteur peut être créé sans informations (défaut)."""
    v = Visiteur()

    assert v.nom == "Anonyme"
    assert v.prenom == ""
    assert v.telephone == ""
    assert v.est_abonne() is False


def test_abonne_initial():
    """Création d'un abonné avec numéro de carte."""
    a = Abonne("Alice", "Premium", "0688888888", "ABN123")

    assert a.nom == "Alice"
    assert a.prenom == "Premium"
    assert a.est_abonne() is True
    assert a.numero_carte == "ABN123"
    assert a.services == []  # services souscrits par défaut
    assert "Abonné(Alice Premium" in str(a)


def test_abonne_ajout_service():
    """Test de l'ajout de services à un abonné."""
    a = Abonne("Marc", "Deluxe", "0699999999", "ABN789")
    
    service_entretien = SERVICES_DISPONIBLES["entretien"]
    a.ajouter_service(service_entretien)

    assert len(a.services) == 1
    assert a.services[0].code == "ENT"


def test_abonne_pas_de_duplicat_service():
    """Un service déjà ajouté ne doit pas être ajouté une seconde fois."""
    a = Abonne("Léo", "Gold", "0677777777", "ABN456")

    service = SERVICES_DISPONIBLES["livraison"]
    a.ajouter_service(service)
    a.ajouter_service(service)  # deuxième tentative

    assert len(a.services) == 1  # pas de doublon


def test_est_abonne_comportement():
    """Vérifie est_abonne() pour chaque type."""
    assert Client("A", "B", "1").est_abonne() is False
    assert Visiteur("C", "D", "2").est_abonne() is False
    assert Abonne("E", "F", "3", "ABN333").est_abonne() is True
