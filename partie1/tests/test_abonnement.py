# tests/test_abonnement.py

import pytest
from model.abonnement import Abonnement
from model.contrat import Contrat
from model.service import Service, SERVICES_DISPONIBLES


def test_creation_abonnement_minimal():
    """Test de base : création d'un abonnement standard."""
    ab = Abonnement(numero="ABN001", type_abonnement="standard")

    assert ab.numero == "ABN001"
    assert ab.type_abonnement == "standard"
    assert isinstance(ab.contrat, Contrat)
    assert ab.services_inclus == []
    assert ab.services_supplementaires == []


def test_abonnement_avec_contrat_et_services_inclus():
    """Test : un contrat avec services inclus est bien interprété."""
    contrat = Contrat(
        id_contrat="CTR1",
        type_contrat="premium",
        services_inclus=[SERVICES_DISPONIBLES["entretien"]]
    )

    ab = Abonnement(
        numero="ABN002",
        type_abonnement="premium",
        contrat=contrat
    )

    assert ab.services_inclus == [SERVICES_DISPONIBLES["entretien"]]
    assert ab.a_place_garantie() is True


def test_ajout_service_supplementaire():
    """Test d'ajout d'un service supplémentaire."""
    ab = Abonnement("ABN003", "standard")

    ab.ajouter_service_supplementaire("livraison")

    assert len(ab.services_supplementaires) == 1
    assert ab.services_supplementaires[0].code == "LIV"


def test_ajout_service_inexistant():
    """L'ajout d'un service invalide ne doit rien changer."""
    ab = Abonnement("ABN004", "standard")

    ab.ajouter_service_supplementaire("xyz")  # code invalide

    assert len(ab.services_supplementaires) == 0


def test_retrait_service_supplementaire():
    """Un service ajouté peut être retiré sans erreur."""
    ab = Abonnement("ABN005", "standard")
    ab.ajouter_service_supplementaire("entretien")

    ab.retirer_service_supplementaire("entretien")

    assert ab.services_supplementaires == []


def test_droits_premium_et_vip():
    """Test des privilèges liés au type d'abonnement."""
    ab1 = Abonnement("ABN006", "premium")
    ab2 = Abonnement("ABN007", "vip")
    ab3 = Abonnement("ABN008", "standard")

    assert ab1.a_place_garantie() is True
    assert ab2.a_place_garantie() is True
    assert ab3.a_place_garantie() is False

    assert ab1.teleporte_prioritaire() is False
    assert ab2.teleporte_prioritaire() is True
    assert ab3.teleporte_prioritaire() is False
