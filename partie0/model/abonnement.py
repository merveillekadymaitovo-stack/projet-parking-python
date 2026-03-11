"""
Module abonnement
=================
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI

Ce module définit la classe :class:`Abonnement`, représentant la souscription
d’un client au service de stationnement **DreamPark**.

Un abonnement est une relation contractuelle entre le client et le parking,
qui lui confère des droits et des avantages spécifiques. Il constitue un
élément central du modèle métier car il conditionne l’accès à certains
services et détermine la priorité de traitement des véhicules.

Fonctionnalités offertes par un abonnement :
--------------------------------------------
- Obtenir des avantages personnalisés (livraison, entretien, maintenance).
- Réserver automatiquement une place grâce au **Pack Garanti**.
- Être prioritaire lors de la prise en charge d’un véhicule.
- Accéder à des statistiques personnalisées (fréquentation, historique).

Durée de validité :
-------------------
Un abonnement possède une période définie par une date de début et une date
de fin. Pendant cette période, il est considéré comme actif. À expiration,
il devient inactif et doit être renouvelé pour conserver les avantages.

Relations avec les autres classes :
-----------------------------------
- :class:`Client` : le client est titulaire de l’abonnement.
- :class:`Service` : certains services ne sont accessibles qu’aux abonnés.
- :class:`Parking` : le parking réserve des places aux abonnés prioritaires.

Contraintes métier :
--------------------
- Un client ne peut avoir qu’un seul abonnement actif à la fois.
- Le type d’abonnement détermine les avantages disponibles.
- Le Pack Garanti assure une place même en cas de saturation du parking.
- La désactivation peut être automatique (expiration) ou manuelle (résiliation).

Exemples d’utilisation :
------------------------
>>> abo = Abonnement("Premium", False, "2025-01-01", "2025-12-31")
>>> abo.activer()
>>> abo.est_actif()
True
>>> abo.avantages()
['Livraison véhicule', 'Entretien prioritaire']

>>> abo2 = Abonnement("Standard", True, "2025-01-01", "2025-06-30")
>>> abo2.desactiver()
>>> abo2.est_actif()
False

Notes pour les tests unitaires :
--------------------------------
- Vérifier l’activation et la désactivation.
- Tester la validité selon les dates (avant, pendant, après expiration).
- Vérifier la liste des avantages selon le type d’abonnement.
- Tester les cas limites (abonnement sans date, abonnement expiré).
"""

class Abonnement:
    """
    Classe Abonnement
    =================

    Représente un abonnement client à **DreamPark**.

    Contexte d’utilisation
    ----------------------
    Lorsqu’un client souscrit à un abonnement :
        1. Il choisit le type d’offre (Standard, Premium, Garanti).
        2. Le système active l’abonnement pour une période donnée.
        3. À expiration, l’abonnement devient inactif.
        4. Les avantages restent disponibles tant que l’abonnement est actif.

    Attributs
    ----------
    label : str
        Type d’abonnement (ex. : "Standard", "Premium", "Garanti").
    actif : bool
        Indique si l’abonnement est actuellement actif.
    date_debut : str
        Date de début de validité (format AAAA-MM-JJ).
    date_fin : str
        Date de fin de validité (format AAAA-MM-JJ).

    Méthodes
    ---------
    activer()
        Active l’abonnement et le rend valide.
    desactiver()
        Désactive l’abonnement (expiration ou résiliation).
    est_actif() -> bool
        Retourne True si l’abonnement est encore valide.
    avantages() -> list[str]
        Retourne la liste des services inclus selon le type d’abonnement.
    """
    
    def __init__(self, label, actif=False, date_debut=None, date_fin=None):
        """Initialise un nouvel abonnement DreamPark."""
        pass

    def activer(self):
        """Active l’abonnement."""
        pass

    def desactiver(self):
        """Désactive l’abonnement."""
        pass

    def est_actif(self):
        """Retourne True si l’abonnement est actuellement valide."""
        pass

    def avantages(self):
        """
        Retourne la liste des avantages offerts selon le type d’abonnement.

        Returns
        -------
        list[str]
            Liste des services inclus dans l’abonnement.
        """
        pass