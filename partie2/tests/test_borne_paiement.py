import pytest
from model.borne_paiement import BornePaiement

def test_verifier_abonnement():
    b = BornePaiement("B1")
    assert b.verifier_abonnement("ABN123")
    assert not b.verifier_abonnement("XYZ")
