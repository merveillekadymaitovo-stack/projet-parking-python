"""
Module acces_controller
=======================

Contrôleur principal coordonnant le use case : Se garer (PARTIE 2).
"""

from model.voiture import Voiture
from model.ticket import Ticket


class AccesController:
    """
    Coordonne le processus d’entrée :
        1. Création du véhicule
        2. Attribution d’une place
        3. Téléportation
        4. Création du ticket
        5. Mise à jour du panneau
    """

    def __init__(self, camera, parking, borne_paiement, teleporteur, panneau_controller):
        self._camera = camera
        self._parking = parking
        self._borne = borne_paiement
        self._teleporteur = teleporteur
        self._panneau = panneau_controller
        self.gui = None  


    # --------------------------------------------------
    # USE CASE : ENTRÉE
    # --------------------------------------------------

    def procedure_entree(
        self,
        nom=None,
        adresse=None,
        immatriculation=None,
        longueur=None,
        hauteur=None
    ):
        """
        Procédure complète d’entrée d’un véhicule.
        """

        #  Création / capture du véhicule
        if immatriculation is None or longueur is None or hauteur is None:
            voiture = self._camera.capturer_infos_vehicule()
            if voiture is None:
                return " Impossible de capturer les informations du véhicule."
        else:
            voiture = Voiture(immatriculation, longueur, hauteur)

        #  Attribution d’une place (libre et compatible)
        place = self._parking.affecter_place(voiture)
        if place is None:
            return " Aucune place compatible disponible."

        #  Téléportation
        message = self._teleporteur.teleporter(voiture, place)
        if isinstance(message, str) and "" in message:
            return message

        #  PAS de garer_voiture() → affecter_place() a déjà occupé la place

        #  Création du ticket
        ticket = Ticket(voiture, place)
        self._parking.ajouter_ticket(ticket)

        #  Mise à jour du panneau
        #  Notifier l'interface graphique
        if self.gui is not None:
            self.gui.refresh_panneau()


        #  Succès
        return {
            "ticket_numero": ticket.numero,
            "place_id": place.id
        }

    def __str__(self):
        return "AccesController"
"""
Module acces_controller
=======================

Contrôleur principal coordonnant le use case : Se garer (PARTIE 2).
"""

from model.voiture import Voiture
from model.ticket import Ticket


class AccesController:
    """
    Coordonne le processus d’entrée :
        1. Création du véhicule
        2. Attribution d’une place
        3. Téléportation
        4. Création du ticket
        5. Mise à jour du panneau
        6. Sauvegarde du parking (nouveau)
    """

    def __init__(self, camera, parking, borne_paiement, teleporteur, panneau_controller):
        self._camera = camera
        self._parking = parking
        self._borne = borne_paiement
        self._teleporteur = teleporteur     # TeleporteurController
        self._panneau = panneau_controller

    # --------------------------------------------------
    # USE CASE : ENTRÉE
    # --------------------------------------------------

    def procedure_entree(
        self,
        nom=None,
        adresse=None,
        immatriculation=None,
        longueur=None,
        hauteur=None
    ):
        """
        Procédure complète d’entrée d’un véhicule.
        """

        #  Création / capture du véhicule
        if immatriculation is None or longueur is None or hauteur is None:
            voiture = self._camera.capturer_infos_vehicule()
            if voiture is None:
                return " Impossible de capturer les informations du véhicule."
        else:
            voiture = Voiture(immatriculation, longueur, hauteur)

        #  Attribution d’une place (libre et compatible)
        place = self._parking.affecter_place(voiture)
        if place is None:
            return " Aucune place compatible disponible."

        #  Téléportation
        message = self._teleporteur.teleporter(voiture, place)
        if isinstance(message, str) and "" in message:
            return message

        #  PAS de garer_voiture() → affecter_place() a déjà occupé la place

        #  Création du ticket
        ticket = Ticket(voiture, place)
        self._parking.ajouter_ticket(ticket)

        #  Sauvegarde du parking (NOUVEAU)
        #    → permet à la Partie 3 de lire les vraies données
        try:
            self._parking.sauvegarder()
        except Exception as e:
            print(f" Erreur lors de la sauvegarde du parking : {e}")

        #  Mise à jour du panneau
        self._panneau.get_places()

        #  Succès
        return {
            "ticket_numero": ticket.numero,
            "place_id": place.id
        }

    def __str__(self):
        return "AccesController"
