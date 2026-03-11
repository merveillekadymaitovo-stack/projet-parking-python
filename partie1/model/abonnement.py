# model/abonnement.py
"""Module représentant les abonnements du parking (Abonnés DreamPark)."""

from model.service import Service, SERVICES_DISPONIBLES
from model.contrat import Contrat


class Abonnement:
    """
    Représente un abonnement au parking DreamPark.
    Un abonnement peut inclure :
        - un contrat (premium, standard…)
        - un numéro d'abonnement unique
        - des services inclus dans le contrat
        - des services supplémentaires souscrits par le client
    """

    def __init__(self, numero, type_abonnement, contrat=None, services_supp=None):
        """
        Args:
            numero (str): Numéro de l'abonnement, ex: "ABN12345"
            type_abonnement (str): Catégorie ("standard", "premium", "vip")
            contrat (Contrat | None): Contrat associé
            services_supp (list[Service] | None): Services supplémentaires souscrits
        """
        self._numero = numero
        self._type_abonnement = type_abonnement
        self._contrat = contrat if contrat else Contrat(
            id_contrat="CTR-DEFAULT",
            type_contrat=type_abonnement,
            services_inclus=[]
        )
        # CORRECTION : Utiliser un seul attribut pour les services supplémentaires
        self._services_supplementaires = services_supp if services_supp else []
        

    # ----------------------------------------------------------------------
    # PROPRIÉTÉS
    # ----------------------------------------------------------------------

    @property
    def numero(self):
        return self._numero

    @property
    def type_abonnement(self):
        return self._type_abonnement

    @property
    def contrat(self):
        return self._contrat

    @property
    def services_inclus(self):
        """Services gratuits inclus dans le contrat."""
        return self._contrat.services_inclus

    @property
    def services_supplementaires(self):
        """Services supplémentaires payants souscrits par le client."""
        # CORRECTION : Retourner le bon attribut
        return self._services_supplementaires

    # ----------------------------------------------------------------------
    # GESTION DES SERVICES
    # ----------------------------------------------------------------------

    def ajouter_service_supplementaire(self, code_service):
        """
        Ajoute un service supplémentaire (payant) à l'abonnement.

        Args:
            code_service (str)
        """
        service = SERVICES_DISPONIBLES.get(code_service)
        if service and service not in self._services_supplementaires:  # CORRECTION : utiliser _services_supplementaires
            self._services_supplementaires.append(service)

    def retirer_service_supplementaire(self, nom_service):
        """Retire un service supplémentaire par son nom."""
        # CORRECTION : Utiliser la même liste que ajouter_service_supplementaire
        services_a_garder = []
        for service in self._services_supplementaires:
            if service.nom.lower() != nom_service.lower():
                services_a_garder.append(service)
        self._services_supplementaires[:] = services_a_garder
        
        # Alternative plus concise :
        # self._services_supplementaires[:] = [
        #     s for s in self._services_supplementaires
        #     if s.nom.lower() != nom_service.lower()
        # ]

    # ----------------------------------------------------------------------
    # DROITS SELON TYPE D’ABONNEMENT
    # ----------------------------------------------------------------------

    def a_place_garantie(self):
        """Retourne True si l'abonnement garantit toujours une place."""
        return self._type_abonnement in ("premium", "vip")

    def teleporte_prioritaire(self):
        """Retourne True si le client passe en priorité dans la file de téléporteurs."""
        return self._type_abonnement == "vip"

    # ----------------------------------------------------------------------
    # REPRÉSENTATION
    # ----------------------------------------------------------------------

    def __str__(self):
        services_supp_str = ', '.join([s.nom for s in self._services_supplementaires]) if self._services_supplementaires else "aucun"
        return f"Abonnement({self._numero}, {self._type_abonnement}, services_supp: {services_supp_str})"

    def __repr__(self):
        return self.__str__()