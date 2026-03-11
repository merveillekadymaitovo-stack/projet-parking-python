import tkinter as tk

from partie2.model.parking import Parking
from partie2.model.camera import Camera
from partie2.model.teleporteur import Teleporteur
from partie2.model.borne_paiement import BornePaiement

from partie3.model.statistiques import Statistiques
from partie3.controller.statistiques_controller import StatistiquesController

from partie2.controller.acces_controller import AccesController
from partie2.controller.sortie_controller import SortieController
from partie2.controller.panneau_controller import PanneauController

from partie4.view.entree_view import EntreeView
from partie4.view.sortie_view import SortieView
from partie4.view.panneau_view import PanneauView
from partie4.view.statistiques_view import StatistiquesView


class GUIController:
    """
    Contrôleur principal de l'interface graphique DreamPark
    """

    def __init__(self, root):
        self.root = root
        
        # Observateurs pour les événements
        self._observers = []
        self._observer_ids = set()  # Pour éviter les doublons

        # ============================
        # MODÈLES
        # ============================
        self.parking = Parking()
        self.parking.initialiser_places_defaut()

        self.camera = Camera("CAM1")
        self.teleporteur = Teleporteur()
        self.borne = BornePaiement("B1")

        # ============================
        # CONTROLLERS
        # ============================
        self.panneau_controller = PanneauController(self.parking)

        self.acces_controller = AccesController(
            camera=self.camera,
            parking=self.parking,
            borne_paiement=self.borne,
            teleporteur=self.teleporteur,
            panneau_controller=self.panneau_controller
        )

        self.sortie_controller = SortieController(
            parking=self.parking,
            teleporteur=self.teleporteur,
            panneau_controller=self.panneau_controller
        )

        # ============================
        # STATISTIQUES
        # ============================
        stats_model = Statistiques(self.parking)
        self.stats_controller = StatistiquesController(stats_model)

        # Injection des stats
        self.acces_controller.stats_controller = self.stats_controller
        self.sortie_controller.stats_controller = self.stats_controller

        # ============================
        # INTERFACE
        # ============================
        self.current_frame = None
        self._build_menu()
        self.show_entree()

        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    # ============================
    # MENU
    # ============================
    def _build_menu(self):
        menu = tk.Menu(self.root)
        self.root.config(menu=menu)

        menu.add_command(label="Entrée client", command=self.show_entree)
        menu.add_command(label="Sortie client", command=self.show_sortie)
        menu.add_command(label="Panneau", command=self.show_panneau)
        menu.add_command(label="Statistiques", command=self.show_statistiques)
        menu.add_command(label="Quitter", command=self._on_close)

    # ============================
    # NAVIGATION
    # ============================
    def _switch_frame(self, frame_class):
        if self.current_frame:
            self.current_frame.destroy()

        self.current_frame = frame_class(self.root, self)
        self.current_frame.pack(fill="both", expand=True)
        
        # Enregistrer la vue comme observateur
        self.register_observer(self.current_frame)

    def show_entree(self):
        self._switch_frame(EntreeView)

    def show_sortie(self):
        self._switch_frame(SortieView)

    def show_panneau(self):
        self._switch_frame(PanneauView)

    def show_statistiques(self):
        self._switch_frame(StatistiquesView)

    # ============================
    # PATTERN OBSERVER
    # ============================
    def register_observer(self, observer):
        """Enregistre un observateur pour les notifications (sans doublons)"""
        observer_id = id(observer)
        
        if observer_id not in self._observer_ids:
            self._observers.append(observer)
            self._observer_ids.add(observer_id)
            print(f"[CONTROLEUR] Observateur enregistré: {observer.__class__.__name__} (ID: {observer_id})")
        else:
            print(f"[CONTROLEUR] Observateur déjà enregistré: {observer.__class__.__name__}")
    
    def unregister_observer(self, observer):
        """Désenregistre un observateur"""
        observer_id = id(observer)
        if observer in self._observers:
            self._observers.remove(observer)
        if observer_id in self._observer_ids:
            self._observer_ids.remove(observer_id)
    
    def notify_observers(self, event_type, data=None):
        """Notifie tous les observateurs d'un événement"""
        print(f"[CONTROLEUR] Notification: {event_type} - Observateurs uniques: {len(self._observers)}")
        
        # Nettoyer les observateurs qui n'existent plus
        self._cleanup_observers()
        
        for observer in self._observers:
            if hasattr(observer, 'on_event'):
                try:
                    observer.on_event(event_type, data)
                except Exception as e:
                    print(f"[CONTROLEUR] Erreur lors de la notification à {observer.__class__.__name__}: {e}")
    
    def _cleanup_observers(self):
        """Nettoie les observateurs qui n'existent plus"""
        valid_observers = []
        valid_ids = set()
        
        for observer in self._observers:
            try:
                # Vérifier si l'observeur existe encore
                if hasattr(observer, 'winfo_exists'):
                    if observer.winfo_exists():
                        valid_observers.append(observer)
                        valid_ids.add(id(observer))
                else:
                    # Pour les objets qui n'ont pas winfo_exists
                    valid_observers.append(observer)
                    valid_ids.add(id(observer))
            except:
                # Si une exception est levée, l'observeur n'existe probablement plus
                pass
        
        self._observers = valid_observers
        self._observer_ids = valid_ids
    
    def force_stats_refresh(self):
        """Force le rafraîchissement des statistiques"""
        print("[CONTROLEUR] Forçage du rafraîchissement des stats")
        # Notifier les observateurs
        self.notify_observers('refresh_stats')
        
        # Rafraîchir directement si la vue stats est active
        if isinstance(self.current_frame, StatistiquesView):
            self.current_frame._refresh(force=True)
    
    def force_panneau_refresh(self):
        """Force le rafraîchissement du panneau"""
        print("[CONTROLEUR] Forçage du rafraîchissement du panneau")
        # Notifier les observateurs
        self.notify_observers('refresh_panneau')
        
        # Rafraîchir directement si la vue panneau est active
        if isinstance(self.current_frame, PanneauView):
            self.current_frame._refresh()

    # ============================
    # RAFRAÎCHISSEMENT GLOBAL
    # ============================
    def refresh_panneau(self):
        """
        Rafraîchit le panneau s'il est affiché
        (appelé après entrée ou sortie)
        """
        if isinstance(self.current_frame, PanneauView):
            self.current_frame._refresh()
        else:
            # Notifier pour un futur rafraîchissement
            self.notify_observers('panneau_needs_refresh')

    # ============================
    # MÉTHODES UTILITAIRES POUR LES VUES
    # ============================
    def vehicle_added(self, vehicle_data):
        """Méthode appelée quand un véhicule est ajouté"""
        print(f"[CONTROLEUR] Véhicule ajouté: {vehicle_data}")
        
        # Notifier tous les observateurs
        self.notify_observers('vehicle_added', vehicle_data)
        
        # Forcer le rafraîchissement des stats
        self.force_stats_refresh()
        
        # Forcer le rafraîchissement du panneau
        self.force_panneau_refresh()
    
    def vehicle_exited(self, vehicle_data):
        """Méthode appelée quand un véhicule sort"""
        print(f"[CONTROLEUR] Véhicule sorti: {vehicle_data}")
        
        # Notifier tous les observateurs
        self.notify_observers('vehicle_exited', vehicle_data)
        
        # Forcer le rafraîchissement des stats
        self.force_stats_refresh()
        
        # Forcer le rafraîchissement du panneau
        self.force_panneau_refresh()

    # ============================
    # FERMETURE
    # ============================
    def _on_close(self):
        try:
            self.parking.sauvegarder("partie2/parking.json")
        except Exception:
            pass
        self.root.destroy()