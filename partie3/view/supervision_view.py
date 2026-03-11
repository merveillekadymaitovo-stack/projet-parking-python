# partie3/view/supervision_view.py
class SupervisionView:
    """
    Vue texte (console) pour l'affichage des statistiques du parking.
    Adaptable plus tard vers HTML ou GUI.
    """

    def afficher_statistiques(self, rapport: dict) -> None:
        print("\n" + "=" * 40)
        print("📊 STATISTIQUES DU PARKING")
        print("=" * 40)

        print(f"Total passages : {rapport.get('total_passages', 0)}")
        print(f"Durée moyenne : {rapport.get('duree_moyenne', 0.0):.2f} h")
        print(f"Montant total : {rapport.get('montant_total', 0.0):.2f} €")

        print("\nRépartition des types de clients :")
        rep_clients = rapport.get("repartition_clients", {})
        if not rep_clients:
            print("  (aucune donnée)")
        else:
            for type_client, nb in rep_clients.items():
                print(f"  - {type_client} : {nb}")

        print("\nRépartition des services utilisés :")
        rep_services = rapport.get("repartition_services", {})
        if not rep_services:
            print("  (aucun service utilisé)")
        else:
            for service, nb in rep_services.items():
                print(f"  - {service} : {nb}")

        taux = rapport.get("taux_occupation", 0.0)
        print(f"\nTaux d'occupation : {taux * 100:.1f} %")
        print("=" * 40 + "\n")
