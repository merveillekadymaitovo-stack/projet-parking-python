"""
Vue console générique pour DreamPark.
Compatible MVC : ConsoleView ne fait que l'affichage et les interactions.
"""

import os


class ConsoleView:
    """Vue console utilisée comme IHM textuelle."""

    # -------------------------------------------------------
    # LANCEMENT
    # -------------------------------------------------------
    def lancer(self):
        """
        Lance la console en appelant MainView.
        """
        from .main_view import MainView  # Import ici pour éviter dépendances circulaires

        self.clear()
        print("=== DreamPark Console ===\n")

        # Créer MainView avec cette ConsoleView comme console
        main_view = MainView(self)
        
        # Exécution de la vue principale
        main_view.afficher_menu_principal()

    # -------------------------------------------------------
    # UTILITAIRES AFFICHAGE
    # -------------------------------------------------------
    def clear(self):
        os.system("cls" if os.name == "nt" else "clear")

    def pause(self, message="Appuyez sur Entrée pour continuer..."):
        input(message)

    def print_header(self, title):
        self.clear()
        print("=" * 40)
        print(f"{title.center(40)}")
        print("=" * 40)

    def print_block(self, text):
        print("\n" + "-" * 40)
        print(text)
        print("-" * 40 + "\n")

    def print_list(self, items, title="Liste :"):
        print(f"\n{title}")
        print("-" * 40)
        for i, item in enumerate(items, start=1):
            print(f"{i}. {item}")
        print("-" * 40)

    # -------------------------------------------------------
    # INPUT
    # -------------------------------------------------------
    def ask(self, message, required=False):
        while True:
            rep = input(message + " ")
            if required and rep.strip() == "":
                print("⚠ Veuillez saisir une valeur.")
            else:
                return rep

    def ask_choice(self, message, choices):
        choices_str = "/".join(choices)
        while True:
            rep = input(f"{message} ({choices_str}) : ").lower()
            if rep in choices:
                return rep
            print(f"⚠ Choix invalide. Options valides : {choices_str}")

    def ask_int(self, message, min_val=None, max_val=None):
        while True:
            try:
                value = int(input(message + " "))
                if min_val is not None and value < min_val:
                    print(f"⚠ La valeur doit être ≥ {min_val}.")
                    continue
                if max_val is not None and value > max_val:
                    print(f"⚠ La valeur doit être ≤ {max_val}.")
                    continue
                return value
            except ValueError:
                print("⚠ Veuillez entrer un entier valide.")

    # -------------------------------------------------------
    # AFFICHAGES SPÉCIFIQUES
    # -------------------------------------------------------
    def show_ticket(self, ticket):
        # CORRECTION : Les services sont des strings, pas des objets
        if ticket.services:
            # Si ce sont des objets Service, utilisez s.nom
            # Si ce sont des strings, utilisez directement s
            try:
                # Essayons de voir si c'est des objets
                services_str = ", ".join([s.nom for s in ticket.services])
            except AttributeError:
                # Si erreur, c'est que ce sont des strings
                services_str = ", ".join(ticket.services)
        else:
            services_str = "aucun"
            
        self.print_block(
            f" Ticket {ticket.numero}\n"
            f"Immatriculation : {ticket.immatriculation}\n"
            f"Type client     : {ticket.type_client}\n"
            f"Place attribuée : {ticket.place_id}\n"
            f"Services        : {services_str}"
        )

    def show_place(self, place):
        statut = "Occupée" if place.occupee else "Libre"
        self.print_block(
            f"Place {place.id} (n°{place.numero}, niveau {place.niveau})\n"
            f"Statut : {statut}"
        )

    def show_parking_state(self, parking):
        self.print_header("ÉTAT DU PARKING")
        print(f"Nom : {parking.nom}")
        print(
            f"Places disponibles : {parking.nb_places_disponibles}/{parking.nb_places_totales}\n"
        )

        print("Quelques places :")
        for place in parking.places[:10]:
            statut = "Occupée" if place.occupee else "Libre"
            print(f" - {place.id} ({statut})")

        print("\n... (affichage limité)")
        self.pause()


# -------------------------------------------------------
# MAIN DIRECT
# -------------------------------------------------------
def main():
    """Lancement direct par python view_console.py"""
    ConsoleView().lancer()


if __name__ == "__main__":
    main()