# controller/service_controller.py
"""Contrôleur gérant les services proposés par le parking."""

from model.service import SERVICES_DISPONIBLES, Service


class ServiceController:
    """
    Gère la logique des services :
        - Vérification des services demandés
        - Accès au catalogue
        - Ajout au ticket
        - Calcul du coût total (pour parties futures)
    """

    def __init__(self):
        # Catalogue basé sur le modèle
        self._catalogue = SERVICES_DISPONIBLES

    # ----------------------------------------------------------
    #                  ACCÈS AU CATALOGUE
    # ----------------------------------------------------------

    def get_service(self, code):
        """
        Retourne un objet Service à partir de son code.
        
        Args:
            code (str): Code du service ("livraison", "entretien", ...)

        Returns:
            Service | None
        """
        return self._catalogue.get(code)

    def service_existe(self, code):
        """Vérifie si un service existe dans le catalogue."""
        return code in self._catalogue

    def get_catalogue(self):
        """Retourne tous les services disponibles."""
        return list(self._catalogue.values())

    # ----------------------------------------------------------
    #               VALIDATION DES SERVICES DEMANDÉS
    # ----------------------------------------------------------

    def filtrer_services_valides(self, services_codes):
        """
        Ne conserve que les services valides (présents dans le catalogue).

        Args:
            services_codes (list[str])

        Returns:
            list[Service]
        """
        services_valides = []
        for code in services_codes:
            service = self.get_service(code)
            if service:
                services_valides.append(service)
        return services_valides

    # ----------------------------------------------------------
    #                  CALCUL DU COÛT TOTAL
    # ----------------------------------------------------------

    def calculer_cout_total(self, services_codes):
        """
        Calcule le coût total des services demandés.

        Args:
            services_codes (list[str])

        Returns:
            float
        """
        total = 0.0
        for code in services_codes:
            service = self.get_service(code)
            if service:
                total += service.tarif
        return total

    # ----------------------------------------------------------
    #                  AJOUT AU TICKET
    # ----------------------------------------------------------

    def appliquer_services_au_ticket(self, ticket, services_codes):
        """
        Ajoute les services valides au ticket.

        Args:
            ticket (Ticket)
            services_codes (list[str])
        """
        services_valides = self.filtrer_services_valides(services_codes)

        for service in services_valides:
            ticket.ajouter_service(service)

        return services_valides
