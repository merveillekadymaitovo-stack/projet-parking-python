"""
Module sortie_controller
========================

Contrôleur chargé de la gestion complète de la sortie
des véhicules du parking DreamPark.
"""

from datetime import datetime


class SortieController:
    """Contrôleur de sortie du parking DreamPark."""

    TARIF_HORAIRE = 2.5

    def __init__(self, parking, teleporteur, panneau_controller):
        self.parking = parking
        self.teleporteur = teleporteur
        self.panneau = panneau_controller

    # --------------------------------------------------
    # PROCÉDURE DE SORTIE
    # --------------------------------------------------

    def procedure_sortie(self, immatriculation: str):
        """
        Procédure complète de sortie d’un véhicule.
        """

        #  Recherche du ticket actif
        ticket = self.parking.trouver_ticket_actif(immatriculation)
        if ticket is None:
            return " Aucun ticket actif trouvé pour ce véhicule."

        voiture = ticket.voiture
        place = ticket.place

        #  Calcul de la durée
        duree = self._calculer_duree(ticket.date_entree)

        #  Calcul du montant
        montant = self._calculer_montant(duree, ticket)

        #  Téléportation vers la sortie
        message_teleport = self.teleporteur.teleporter(voiture, place)

        #  Libération de la place
        if place:
            place.liberer()

        #  Clôture du ticket
        ticket.cloturer(date_sortie=datetime.now(), montant=montant)

        #  Sauvegarde du parking (NOUVEAU)
        #    → enregistre la libération de la place
        #    → enregistre la date de sortie et le montant
        try:
            self.parking.sauvegarder()
        except Exception as e:
            print(f" Erreur lors de la sauvegarde du parking : {e}")

        #  Mise à jour du panneau
        self.panneau.get_places()

        #  Succès
        return {
            "ticket_numero": ticket.numero,
            "duree": duree,
            "montant": montant,
            "message": message_teleport
        }

    # --------------------------------------------------
    # CALCULS
    # --------------------------------------------------

    def _calculer_duree(self, date_entree: datetime) -> float:
        delta = datetime.now() - date_entree
        return max(delta.total_seconds() / 3600, 0.5)

    def _calculer_montant(self, duree: float, ticket) -> float:
        montant = duree * self.TARIF_HORAIRE
        for service in ticket.services:
            montant += service.prix
        return round(montant, 2)

    def __str__(self):
        return "SortieController"
