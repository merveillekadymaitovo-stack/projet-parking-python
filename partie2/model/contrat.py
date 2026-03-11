"""
Module contrat
==============

Représente un contrat d’abonnement DreamPark (PARTIE 2).
Un contrat définit les services inclus et les droits de base.
"""

class Contrat:
    """Contrat d’abonnement associé à un client abonné."""

    def __init__(self, id_contrat: str, type_contrat: str, services_inclus=None):
        """
        Args:
            id_contrat (str): Identifiant du contrat (ex: "CTR-STD", "CTR-PREM")
            type_contrat (str): Type du contrat ("standard", "premium", "vip")
            services_inclus (list[Service] | None): Services inclus automatiquement
        """
        self._id = id_contrat
        self._type_contrat = type_contrat.lower()
        self._services_inclus = services_inclus if services_inclus else []

    # -------------------------------------------------------
    # PROPRIÉTÉS
    # -------------------------------------------------------

    @property
    def id(self):
        return self._id

    @property
    def type_contrat(self):
        return self._type_contrat

    @property
    def services_inclus(self):
        """Liste des services inclus dans le contrat."""
        return self._services_inclus

    # -------------------------------------------------------
    # MÉTHODES
    # -------------------------------------------------------

    def ajouter_service_inclus(self, service):
        """Ajoute un service inclus au contrat."""
        if service not in self._services_inclus:
            self._services_inclus.append(service)

    def retirer_service_inclus(self, nom_service: str):
        """Retire un service inclus par son nom."""
        self._services_inclus[:] = [
            s for s in self._services_inclus
            if s.nom.lower() != nom_service.lower()
        ]

    # -------------------------------------------------------
    # REPRÉSENTATION
    # -------------------------------------------------------

    def __str__(self):
        return (
            f"Contrat({self._id}, type={self._type_contrat}, "
            f"services_inclus={len(self._services_inclus)})"
        )

    def __repr__(self):
        return self.__str__()
