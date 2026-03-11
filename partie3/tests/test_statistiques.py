# partie3/tests/test_statistiques.py
from datetime import datetime, timedelta

from partie3.model.statistiques import Statistiques


class FakeTicket:
    def __init__(
        self,
        date_entree: datetime,
        date_sortie: datetime,
        montant: float,
        type_client: str = "simple",
        services=None,
    ):
        self.date_entree = date_entree
        self.date_sortie = date_sortie
        self.montant = montant
        self.type_client = type_client
        self.services = services or []


class FakePlace:
    def __init__(self, occupee: bool):
        self.occupee = occupee


class FakeParking:
    def __init__(self, tickets=None, places=None):
        self.tickets = tickets or []
        self.places = places or []


def test_total_passages():
    p = FakeParking(
        tickets=[
            FakeTicket(datetime.now(), datetime.now(), 2.0),
            FakeTicket(datetime.now(), datetime.now(), 3.0),
        ]
    )
    stats = Statistiques(p)
    assert stats.total_passages() == 2


def test_duree_moyenne():
    now = datetime.now()
    t1 = FakeTicket(now, now + timedelta(hours=1), 2.0)
    t2 = FakeTicket(now, now + timedelta(hours=3), 4.0)
    p = FakeParking(tickets=[t1, t2])
    stats = Statistiques(p)
    assert abs(stats.duree_moyenne() - 2.0) < 1e-6


def test_montant_total():
    now = datetime.now()
    t1 = FakeTicket(now, now, 2.5)
    t2 = FakeTicket(now, now, 3.5)
    p = FakeParking(tickets=[t1, t2])
    stats = Statistiques(p)
    assert abs(stats.montant_total() - 6.0) < 1e-6


def test_repartition_clients():
    now = datetime.now()
    t1 = FakeTicket(now, now, 2.0, type_client="simple")
    t2 = FakeTicket(now, now, 2.0, type_client="abonne")
    t3 = FakeTicket(now, now, 2.0, type_client="simple")
    p = FakeParking(tickets=[t1, t2, t3])
    stats = Statistiques(p)
    rep = stats.repartition_clients()
    assert rep["simple"] == 2
    assert rep["abonne"] == 1


def test_repartition_services():
    now = datetime.now()
    t1 = FakeTicket(now, now, 2.0, services=["lavage", "recharge"])
    t2 = FakeTicket(now, now, 2.0, services=["lavage"])
    p = FakeParking(tickets=[t1, t2])
    stats = Statistiques(p)
    rep = stats.repartition_services()
    assert rep["lavage"] == 2
    assert rep["recharge"] == 1


def test_taux_occupation():
    places = [FakePlace(True), FakePlace(False), FakePlace(True), FakePlace(False)]
    p = FakeParking(places=places)
    stats = Statistiques(p)
    assert abs(stats.taux_occupation() - 0.5) < 1e-6
