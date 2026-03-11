"""
Module service_controller
=========================

Contrôleur chargé de la gestion des services optionnels du parking DreamPark.

Responsabilités :
- Vérifier l’existence d’un service
- Créer des services à partir de leur nom
- Associer les services aux tickets
- Ne contient aucune logique métier complexe (MVC strict)
"""

from model.service import Service, SERVICES_DISPONIBLES


class ServiceController:
    """Contrôleur des services optionnels."""

    # --------------------------------------------------
    # VÉRIFICATION
    # --------------------------------------------------

    def service_existe(self, nom_service: str) -> bool:
        """
        Vérifie si un service existe.
        """
        return nom_service.lower() in SERVICES_DISPONIBLES

    # --------------------------------------------------
    # CRÉATION
    # --------------------------------------------------

    def creer_service(self, nom_service: str) -> Service | None:
        """
        Crée un service valide à partir de son nom.
        """
        nom_service = nom_service.lower()

        if not self.service_existe(nom_service):
            return None

        return Service(nom_service)

    # --------------------------------------------------
    # ASSOCIATION AU TICKET
    # --------------------------------------------------

    def ajouter_service_au_ticket(self, ticket, nom_service: str) -> bool:
        """
        Ajoute un service à un ticket si possible.
        """
        service = self.creer_service(nom_service)
        if service is None:
            return False

        ticket.ajouter_service(service)
        return True

    # --------------------------------------------------
    # LISTE DES SERVICES
    # --------------------------------------------------

    def lister_services_disponibles(self) -> list[str]:
        """
        Retourne la liste des services disponibles.
        """
        return list(SERVICES_DISPONIBLES.keys())

    def __str__(self):
        return "ServiceController"
