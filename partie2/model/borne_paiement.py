"""
Module borne_paiement
====================

Borne de paiement du parking DreamPark (PARTIE 2).
Gère :
- paiement
- abonnements
- services
- délivrance des tickets
"""

from datetime import datetime
from model.service import SERVICES_DISPONIBLES


class BornePaiement:
    """Borne de paiement DreamPark."""

    def __init__(self, id_borne: str):
        self._id = id_borne

    # -------------------------------------------------------
    # ABONNEMENT
    # -------------------------------------------------------

    def verifier_abonnement(self, numero_abonnement: str) -> bool:
        """
        Vérifie la validité d’un abonnement.
        Règle simple : commence par 'ABN'
        """
        return isinstance(numero_abonnement, str) and numero_abonnement.startswith("ABN")

    # -------------------------------------------------------
    # PAIEMENT
    # -------------------------------------------------------

    def demander_paiement(self, montant: float, mode: str):
        """Simule un paiement."""
        print(f"[BORNE {self._id}] Paiement accepté : {montant:.2f} € ({mode})")

    # -------------------------------------------------------
    # SERVICES
    # -------------------------------------------------------

    def proposer_services(self) -> list:
        """
        Propose des services optionnels.
         Version non interactive (tests)
        """
        return []

    # -------------------------------------------------------
    # TICKET
    # -------------------------------------------------------

    def delivrer_ticket(
        self,
        type_client: str,
        immatriculation: str,
        place_id: str,
        mode_paiement: str,
        services=None
    ):
        """
        Délivre un ticket (version simplifiée pour la partie 2).
        """
        from model.ticket import Ticket  # import local = OK

        services = services or []

        ticket = Ticket(
            type_client=type_client,
            mode_paiement=mode_paiement,
            immatriculation=immatriculation,
            services=services
        )

        ticket.place_id = place_id
        ticket.date_entree = datetime.now()

        print(f"[BORNE {self._id}] Ticket {ticket.numero} délivré")
        return ticket

    # -------------------------------------------------------
    # DIVERS
    # -------------------------------------------------------

    @property
    def id(self):
        return self._id

    def __str__(self):
        return f"BornePaiement({self._id})"
