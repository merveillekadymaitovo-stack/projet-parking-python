"""
Module borne_controller
=======================
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Ce module définit la classe :class:`BorneController`, représentant la borne
de tickets et de paiement du parking DreamPark.

Contexte d’utilisation
----------------------
La borne est utilisée par les clients pour :
    - obtenir un ticket de stationnement,
    - choisir un mode de paiement (CB ou espèces),
    - souscrire ou résilier un abonnement,
    - demander des services (livraison, entretien, maintenance).

Attributs
---------
parking : Parking
    Instance du parking.
client : Client
    Client en cours de traitement.

Méthodes
--------
delivrer_ticket(client) -> str
    Génère un ticket pour le client.
proposer_services() -> list[str]
    Retourne la liste des services disponibles.
proposer_abonnements(client) -> list[str]
    Retourne les abonnements proposés au client.
proposer_type_paiement() -> list[str]
    Retourne les modes de paiement disponibles.
recuperer_infos_carte(client) -> str
    Simule la lecture d’une carte d’abonnement.

Exemple
-------
>>> borne = BorneController(parking)
>>> borne.delivrer_ticket(client)
"Ticket délivré - Téléporteur activé"
"""

class BorneController:
    """Contrôleur de gestion des bornes DreamPark."""

    def __init__(self, parking):
        """Initialise la borne avec une référence au parking."""
        pass

    def delivrer_ticket(self, client):
        """Délivre un ticket pour le client."""
        pass

    def proposer_services(self):
        """Retourne la liste des services disponibles."""
        pass

    def proposer_abonnements(self, client):
        """Retourne les abonnements proposés au client."""
        pass

    def proposer_type_paiement(self):
        """Retourne les modes de paiement disponibles."""
        pass

    def recuperer_infos_carte(self, client):
        """Simule la lecture d’une carte d’abonnement."""
        pass
