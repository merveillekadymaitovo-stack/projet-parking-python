"""
Module borne_controller
=======================

Contrôleur de la borne de paiement (Partie 2).
Aucune logique métier : orchestration uniquement.
"""

from model.ticket import Ticket


class BorneController:
    """Contrôleur de la borne de paiement."""

    def __init__(self, borne):
        """
        Args:
            borne (BornePaiement): Modèle de borne
        """
        self._borne = borne

    # --------------------------------------------------
    # USE CASE : CRÉATION TICKET
    # --------------------------------------------------

    def creer_ticket(
        self,
        type_client: str,
        mode_paiement: str,
        immatriculation: str,
        services=None
    ) -> Ticket:
        """
        Crée un ticket via la borne.

        Returns
        -------
        Ticket
        """
        services = services or []

        ticket = Ticket(
            type_client=type_client,
            mode_paiement=mode_paiement,
            immatriculation=immatriculation,
            services=services
        )

        self._borne.delivrer_ticket(ticket)
        return ticket

    def __str__(self):
        return "BorneController"
