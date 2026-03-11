# model/contract.py
"""Module représentant un contrat d'abonnement."""

class Contrat:
    """Représente un contrat d’abonnement pour un client."""

    def __init__(self, id_contrat, type_contrat, services_inclus=None):
        """
        Args:
            id_contrat (str): Code du contrat
            type_contrat (str): Type du contrat (ex: "premium", "standard")
            services_inclus (list): Services inclus automatiquement
        """
        self._id = id_contrat
        self._type_contrat = type_contrat
        self._services_inclus = services_inclus or []

    @property
    def id(self):
        return self._id

    @property
    def type_contrat(self):
        return self._type_contrat

    @property
    def services_inclus(self):
        return self._services_inclus

    def ajouter_service(self, service):
        """Ajoute un service au contrat."""
        if service not in self._services_inclus:
            self._services_inclus.append(service)

    def __str__(self):
        return f"Contrat({self._id}, {self._type_contrat})"
