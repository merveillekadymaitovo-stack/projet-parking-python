# model/ticket.py
"""Module représentant un ticket de parking."""

from datetime import datetime

class Ticket:
    """Représente un ticket de parking."""
    
    _compteur = 1000
    
    def __init__(self, type_client, mode_paiement, immatriculation=None, services=None):
        """
        Initialise un ticket.
        
        Args:
            type_client (str): "abonne" ou "visiteur"
            mode_paiement (str): "especes" ou "CB"
            immatriculation (str, optional): Immatriculation du véhicule
            services (list, optional): Liste des services supplémentaires
        """
        Ticket._compteur += 1
        self._numero = f"TK{Ticket._compteur}"
        self._date_heure = datetime.now()
        self._type_client = type_client
        self._mode_paiement = mode_paiement
        self._immatriculation = immatriculation
        self._place_id = None
        self._services = services or []  # Utiliser liste vide si None
    
    @property
    def numero(self):
        """Numéro unique du ticket."""
        return self._numero
    
    @property
    def date_heure(self):
        """Date et heure de création du ticket."""
        return self._date_heure
    
    @property
    def type_client(self):
        """Type de client (abonne ou visiteur)."""
        return self._type_client
    
    @property
    def mode_paiement(self):
        """Mode de paiement (especes ou CB)."""
        return self._mode_paiement
    
    @property
    def immatriculation(self):
        """Immatriculation du véhicule."""
        return self._immatriculation
    
    @immatriculation.setter
    def immatriculation(self, value):
        """Définit l'immatriculation du véhicule."""
        self._immatriculation = value
    
    @property
    def place_id(self):
        """Identifiant de la place attribuée."""
        return self._place_id
    
    @place_id.setter
    def place_id(self, value):
        """Définit l'identifiant de la place."""
        self._place_id = value
    
    @property
    def services(self):
        """Liste des services supplémentaires."""
        return self._services
    
    def ajouter_service(self, service):
        """Ajoute un service au ticket.
        
        Args:
            service (str): Nom du service à ajouter
        """
        if service not in self._services:
            self._services.append(service)
    
    def __str__(self):
        """Représentation textuelle du ticket."""
        base = f"Ticket {self._numero} - {self._date_heure.strftime('%d/%m/%Y %H:%M')}"
        
        if self._immatriculation:
            base += f" - Immat:{self._immatriculation}"
        
        if self._place_id:
            base += f" - Place:{self._place_id}"
        
        if self._type_client:
            base += f" - Type:{self._type_client}"
        
        if self._mode_paiement:
            base += f" - Paiement:{self._mode_paiement}"
        
        if self._services:
            services_str = ', '.join(str(s) for s in self._services)
            base += f" - Services:{services_str}"
        
        return base
    
    def __repr__(self):
        """Représentation technique du ticket."""
        return f"Ticket(numero='{self._numero}', type_client='{self._type_client}', immatriculation='{self._immatriculation}')"