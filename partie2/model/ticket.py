"""
Module ticket
=============

Représente un ticket de parking DreamPark.
Compatible PARTIE 1 (tests) et PARTIE 2 (programme réel).
"""

from datetime import datetime


class Ticket:
    _compteur = 1000

    def __init__(self, *args):
        """
        Trois modes possibles :
         Mode PARTIE 2 (programme réel) :
            Ticket(voiture, place)

         Mode PARTIE 1 (tests) :
            Ticket(type_client, mode_paiement, immatriculation, services)

         Mode PARTIE 1 (tests simplifiés) :
            Ticket(type_client, mode_paiement)
        """

        Ticket._compteur += 1
        self.numero = f"TK{Ticket._compteur}"

        # --------------------------------------------------
        #  MODE PARTIE 2 : Ticket(voiture, place)
        # --------------------------------------------------
        if len(args) == 2 and not isinstance(args[0], str):
            voiture, place = args
            self.voiture = voiture
            self.place = place
            self.immatriculation = voiture.immatriculation
            self.type_client = "visiteur"
            self.mode_paiement = "CB"
            self.services = []
            self.date_entree = datetime.now()
            self.date_sortie = None
            self.montant = 0.0
            return

        #  MODE PARTIE 1 : Ticket(type_client, mode_paiement, immatriculation, services)
        if len(args) == 4:
            type_client, mode_paiement, immatriculation, services = args
            self.type_client = type_client
            self.mode_paiement = mode_paiement
            self.immatriculation = immatriculation
            self.voiture = None
            self.place = None
            self.services = services if services is not None else []
            self.date_entree = datetime.now()
            self.date_sortie = None
            self.montant = 0.0
            return

        #  MODE PARTIE 1 SIMPLIFIÉ : Ticket(type_client, mode_paiement)
        if len(args) == 2 and isinstance(args[0], str):
            type_client, mode_paiement = args
            self.type_client = type_client
            self.mode_paiement = mode_paiement
            self.immatriculation = None
            self.voiture = None
            self.place = None
            self.services = []
            self.date_entree = datetime.now()
            self.date_sortie = None
            self.montant = 0.0
            return

        raise TypeError("Constructeur Ticket invalide.")

    # --------------------------------------------------
    # SERVICES
    # --------------------------------------------------

    def ajouter_service(self, service):
        self.services.append(service)

    # --------------------------------------------------
    # ÉTAT DU TICKET
    # --------------------------------------------------

    def est_actif(self):
        return self.date_sortie is None

    # --------------------------------------------------
    # CLÔTURE
    # --------------------------------------------------

    def cloturer(self, date_sortie, montant):
        self.date_sortie = date_sortie
        self.montant = montant

    # -------------------------------------------------------
    # SERIALISATION / DESERIALISATION
    # -------------------------------------------------------

    def to_dict(self) -> dict:
        """
        Convertit le ticket en dictionnaire pour sauvegarde JSON.
        On ne sauvegarde pas l'objet voiture/place (trop complexe),
        mais uniquement les infos nécessaires aux statistiques.
        """
        return {
            "numero": self.numero,
            "immatriculation": self.immatriculation,
            "type_client": self.type_client,
            "mode_paiement": self.mode_paiement,
            "services": [s.nom if hasattr(s, "nom") else str(s) for s in self.services],
            "date_entree": self.date_entree.isoformat() if self.date_entree else None,
            "date_sortie": self.date_sortie.isoformat() if self.date_sortie else None,
            "montant": self.montant,
        }

    @staticmethod
    def from_dict(data: dict) -> "Ticket":
        """
        Reconstruit un ticket minimal pour les statistiques.
        On ne recrée pas voiture/place (inutile pour Partie 3).
        """
        t = Ticket(data.get("type_client", "visiteur"),
                   data.get("mode_paiement", "CB"))

        # On remplace le numéro auto-généré par celui du JSON
        t.numero = data["numero"]

        t.immatriculation = data.get("immatriculation")
        t.services = data.get("services", [])

        # Dates
        if data.get("date_entree"):
            t.date_entree = datetime.fromisoformat(data["date_entree"])
        if data.get("date_sortie"):
            t.date_sortie = datetime.fromisoformat(data["date_sortie"])

        t.montant = data.get("montant", 0.0)

        return t

    # --------------------------------------------------

    def __str__(self):
        return f"Ticket {self.numero} – {self.immatriculation}"
