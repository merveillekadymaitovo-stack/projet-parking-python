"""
Module abonnement
=================

Représente les abonnements du parking DreamPark (PARTIE 2).
Un abonnement influence :
- l'accès au parking
- la priorité
- les services
- le paiement
"""

from model.service import SERVICES_DISPONIBLES
from model.contrat import Contrat


class Abonnement:
    """
    Abonnement DreamPark.

    Un abonnement possède :
    - un numéro unique
    - un type (standard, premium, vip)
    - un contrat
    - des services inclus
    - des services supplémentaires payants
    """

    # -------------------------------------------------------
    # INITIALISATION
    # -------------------------------------------------------

    def __init__(self, numero: str, type_abonnement: str, contrat: Contrat | None = None):
        self._numero = numero
        self._type_abonnement = type_abonnement.lower()

        self._contrat = contrat if contrat else Contrat(
            id_contrat="CTR-DEFAULT",
            type_contrat=self._type_abonnement,
            services_inclus=[]
        )

        self._services_supplementaires: list = []

    # -------------------------------------------------------
    # PROPRIÉTÉS
    # -------------------------------------------------------

    @property
    def numero(self) -> str:
        return self._numero

    @property
    def type_abonnement(self) -> str:
        return self._type_abonnement

    @property
    def contrat(self) -> Contrat:
        return self._contrat

    @property
    def services_inclus(self) -> list:
        """Services gratuits inclus dans le contrat."""
        return self._contrat.services_inclus

    @property
    def services_supplementaires(self) -> list:
        """Services payants ajoutés par l’abonné."""
        return self._services_supplementaires

    @property
    def tous_les_services(self) -> list:
        """Services totaux (inclus + payants)."""
        return list(set(self.services_inclus + self.services_supplementaires))

    # -------------------------------------------------------
    # GESTION DES SERVICES
    # -------------------------------------------------------

    def ajouter_service_supplementaire(self, code_service: str) -> bool:
        """
        Ajoute un service payant à l’abonnement.

        Returns
        -------
        bool : True si ajouté, False sinon
        """
        service = SERVICES_DISPONIBLES.get(code_service)
        if service and service not in self._services_supplementaires:
            self._services_supplementaires.append(service)
            return True
        return False

    def retirer_service_supplementaire(self, nom_service: str):
        """Retire un service payant par son nom."""
        self._services_supplementaires[:] = [
            s for s in self._services_supplementaires
            if s.nom.lower() != nom_service.lower()
        ]

    # -------------------------------------------------------
    # DROITS ET AVANTAGES (PARTIE 2)
    # -------------------------------------------------------

    def a_place_garantie(self) -> bool:
        """L’abonné est sûr d’avoir une place."""
        return self._type_abonnement in ("premium", "vip")

    def teleportation_prioritaire(self) -> bool:
        """L’abonné passe en priorité."""
        return self._type_abonnement == "vip"

    def taux_reduction(self) -> float:
        """Réduction appliquée au paiement."""
        if self._type_abonnement == "vip":
            return 0.50
        if self._type_abonnement == "premium":
            return 0.20
        return 0.0

    def appliquer_reduction(self, montant: float) -> float:
        """Applique la réduction au montant."""
        reduction = self.taux_reduction()
        return round(montant * (1 - reduction), 2)

    # -------------------------------------------------------
    # REPRÉSENTATION
    # -------------------------------------------------------

    def __str__(self):
        return (
            f"Abonnement({self._numero}, {self._type_abonnement}, "
            f"services={len(self.tous_les_services)}, "
            f"reduction={int(self.taux_reduction() * 100)}%)"
        )

    def __repr__(self):
        return self.__str__()
