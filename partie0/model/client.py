"""
Module client
=============
@auteurs:
    - Kady Merveille MAITOVO
    - annie claudia GACUTI
    
    
Ce module définit la classe :class:`Client`, représentant un utilisateur du
parking **DreamPark**. Le client est au cœur du système et interagit avec les
différents composants (accès, borne, téléporteur, panneau d’affichage).

Contexte d’utilisation
----------------------
Un client peut :
    - posséder une ou plusieurs voitures,
    - souscrire à un abonnement (standard, premium, pack garanti),
    - demander des services (livraison, entretien, maintenance),
    - entrer et sortir du parking via un accès,
    - consulter ses options et modifier ses préférences.

Les passages des clients sont enregistrés pour établir des statistiques
de fréquentation et proposer des offres adaptées.

Relations avec les autres classes
---------------------------------
- :class:`Voiture` : véhicule associé au client.
- :class:`Abonnement` : contrat liant le client au parking.
- :class:`Service` : permet de déclencher des opérations de maintenance ou livraison.
- :class:`Parking` : attribue des places selon le statut du client.

Contraintes métier
------------------
- Un seul abonnement actif par client.
- Un client doit posséder au moins une voiture pour accéder au parking.
- Certains services sont réservés aux clients abonnés.

Attributs
---------
nom : str
    Nom du client.
adresse : str
    Adresse du client.
maVoiture : Voiture
    Voiture principale associée au client.
monAbonnement : Abonnement
    Abonnement actif du client.
nbFrequentations : int
    Nombre total de passages dans le parking.
estSuperAbonne : bool
    Indique si le client bénéficie du pack garanti.

Méthodes
--------
s_abonner(abonnement)
    Souscrit un abonnement et active les avantages associés.
se_desabonner()
    Résilie l’abonnement en cours.
nouvelle_voiture(immat, hauteur, longueur)
    Associe une nouvelle voiture au client.
demander_livraison(date, heure, adresse)
    Demande la livraison de la voiture à une adresse donnée.
demander_entretien()
    Demande un entretien du véhicule.
demander_maintenance()
    Demande une maintenance du véhicule.

Exemple
-------
>>> c = Client("Alice", "Toulouse")
>>> c.nouvelle_voiture("AB-123-CD", 1.8, 4.0)
>>> abo = Abonnement("Premium")
>>> c.s_abonner(abo)
>>> c.demander_livraison("2025-12-01", 18, "Cinéma Toulouse")

Notes pour les tests unitaires
------------------------------
- Vérifier qu’un client peut s’abonner et se désabonner correctement.
- Vérifier la création d’une nouvelle voiture.
- Tester les cas d’accès à un service sans abonnement.
- Compter correctement les fréquentations enregistrées.
"""

class Client:
    """
    Classe Client
    =============

    Représente un utilisateur du système **DreamPark**.
    """

    def __init__(self, nom, adresse):
        """Initialise un client avec son nom et son adresse."""
        pass

    def s_abonner(self, abonnement):
        """Souscrit à un abonnement et active les avantages associés."""
        pass

    def se_desabonner(self):
        """Résilie l’abonnement en cours du client."""
        pass

    def nouvelle_voiture(self, immat, hauteur, longueur):
        """Ajoute une voiture principale au client."""
        pass

    def demander_livraison(self, date, heure, adresse):
        """Demande la livraison de la voiture à une adresse spécifique."""
        pass

    def demander_entretien(self):
        """Demande un entretien du véhicule."""
        pass

    def demander_maintenance(self):
        """Demande une maintenance du véhicule."""
        pass
