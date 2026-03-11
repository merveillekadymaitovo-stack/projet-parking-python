# model/borne.py
"""Module représentant une borne de parking."""

class Borne:
    """Gère les interactions avec le client et la délivrance des tickets."""
    
    def __init__(self, id_borne):
        """
        Initialise une borne.
        
        Args:
            id_borne (str): Identifiant de la borne
        """
        self._id = id_borne
    
    @property
    def id(self):
        return self._id
    
    def poser_questions(self):
        """
        Pose les questions au client.
        
        Returns:
            dict: Informations collectées
        """
        # Cette méthode sera appelée par le contrôleur
        # qui gèrera l'interaction réelle avec l'utilisateur
        return {}
    
    def verifier_abonnement(self, numero_carte):
        """
        Vérifie la validité d'une carte d'abonnement.
        
        Args:
            numero_carte (str): Numéro de carte
            
        Returns:
            bool: True si valide
        """
        # Simulation - à implémenter avec une vraie base de données
        return numero_carte.startswith("ABN")
    
    def delivrer_ticket(self, type_client, mode_paiement, immatriculation=None, services=None):
        services = services or []
        from .ticket import Ticket
        return Ticket(type_client, mode_paiement, immatriculation, services)

        """
        Délivre un ticket.
        
        Args:
            type_client (str): Type de client
            mode_paiement (str): Mode de paiement
            immatriculation (str): Immatriculation
            
        Returns:
            Ticket: Le ticket créé
        """
        from .ticket import Ticket
        return Ticket(type_client, mode_paiement, immatriculation)
    
    def __str__(self):
        return f"Borne({self._id})"