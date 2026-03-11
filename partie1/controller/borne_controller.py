# controller/borne_controller.py
"""Contrôleur gérant les interactions avec la borne de parking."""

from model.ticket import Ticket


class BorneController:
    """Contrôleur associé à une borne de parking.
    
    Gère :
    - la vérification de l’abonnement,
    - la création des tickets,
    - la sélection du mode de paiement,
    - l'ajout éventuel de services.
    """

    def __init__(self, borne):
        """
        Args:
            borne (Borne): La borne du modèle.
        """
        self._borne = borne

    # ----------------------------------------------------------
    #        MÉTHODES DE GESTION DU CLIENT / ABONNEMENT
    # ----------------------------------------------------------

    def est_abonne_valide(self, client):
        """
        Vérifie si le client est un abonné valide.
        Utilise borne.verifier_abonnement() si numéro carte dispo.

        Args:
            client (Client ou Abonne)
        Returns:
            bool
        """
        if client.est_abonne():
            # On suppose que les abonnés ont une carte
            return self._borne.verifier_abonnement(client.numero_carte)
        return False

    # ----------------------------------------------------------
    #                       TICKET
    # ----------------------------------------------------------

    def creer_ticket(self, client, mode_paiement, voiture, services=None):
        """
        Crée un ticket via la borne, avec le type de client + immatriculation.

        Args:
            client (Client): visiteur ou abonné
            mode_paiement (str): "CB" ou "especes"
            voiture (Voiture): véhicule détecté
            services (list[str] ou list[Service], optional)

        Returns:
            Ticket
        """
        services = services or []

        type_client = "abonne" if client.est_abonne() else "visiteur"
        from model.service import SERVICES_DISPONIBLES, Service

    # Convertir services (str → Service)
        services_objs = []
        for s in services or []:
            if isinstance(s, str):
                s_key = s.lower()
                if s_key not in SERVICES_DISPONIBLES:
                    raise ValueError(f"Service inconnu : {s}")
                services_objs.append(SERVICES_DISPONIBLES[s_key])
            else:
                services_objs.append(s)


        # La borne crée le ticket selon ton modèle
        ticket = self._borne.delivrer_ticket(
            type_client=type_client,
            mode_paiement=mode_paiement,
            immatriculation=voiture.immatriculation
        )

        # On applique les services éventuellement choisis
        for s in services:
            ticket.ajouter_service(s)

        return ticket

    # ----------------------------------------------------------
    #                   MODE DE PAIEMENT
    # ----------------------------------------------------------

    def verifier_mode_paiement(self, mode_paiement):
        """
        Vérifie si le mode de paiement est valide.

        Args:
            mode_paiement (str)

        Returns:
            bool
        """
        return mode_paiement.lower() in ("cb", "especes")
