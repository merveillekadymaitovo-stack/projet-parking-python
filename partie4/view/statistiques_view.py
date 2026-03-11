import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
import datetime


class StatistiquesView(tk.Frame):
    """
    Vue des statistiques DreamPark - Design conforme à l'image
    """

    def __init__(self, root, gui):
        super().__init__(root, bg="#F8F9FA")
        self.gui = gui
        self.needs_refresh = False  # Flag pour indiquer qu'un rafraîchissement est nécessaire
        
        # Cache pour éviter les rafraîchissements trop fréquents
        self.last_refresh_time = None
        self.last_data = None

        self._build_widgets()
        
        # Initialiser les graphiques UNE FOIS
        self._init_charts()
        
        # Premier rafraîchissement
        self._refresh()
        
        # Rafraîchissement automatique
        self._start_auto_refresh()
        
        # Enregistrer comme observateur
        if hasattr(self.gui, 'register_observer'):
            self.gui.register_observer(self)

    def _build_widgets(self):
        # ============================
        # HEADER
        # ============================
        header = tk.Frame(self, bg="white", height=100)
        header.pack(fill="x", side="top")
        
        # Titre principal
        tk.Label(
            header,
            text="Statistiques et Analyses",
            font=("Segoe UI", 20, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w", padx=40, pady=(25, 5))
        
        tk.Label(
            header,
            text="Vue d'ensemble de l'activité du parking",
            font=("Segoe UI", 11),
            fg="#6B7280",
            bg="white"
        ).pack(anchor="w", padx=40, pady=(0, 20))
        
        # Ligne de séparation
        tk.Frame(header, bg="#E5E7EB", height=2).pack(fill="x")

        # ============================
        # CONTENU PRINCIPAL
        # ============================
        main_container = tk.Frame(self, bg="#F8F9FA")
        main_container.pack(fill="both", expand=True, padx=40, pady=30)

        # ============================
        # SECTION HAUTE - KPI CARDS
        # ============================
        kpi_frame = tk.Frame(main_container, bg="#F8F9FA")
        kpi_frame.pack(fill="x", pady=(0, 40))

        # KPI 1: Total Véhicules
        kpi1 = self._create_kpi_card(kpi_frame, "Total Véhicules", "0", "#3B82F6")
        kpi1.pack(side="left", fill="both", expand=True, padx=(0, 15))

        # KPI 2: Revenus Totaux
        kpi2 = self._create_kpi_card(kpi_frame, "Revenus Totaux", "0.00€", "#10B981")
        kpi2.pack(side="left", fill="both", expand=True, padx=15)

        # KPI 3: Durée Moyenne
        kpi3 = self._create_kpi_card(kpi_frame, "Durée Moyenne", "0.0h", "#F59E0B")
        kpi3.pack(side="left", fill="both", expand=True, padx=15)

        # KPI 4: Abonnés
        kpi4 = self._create_kpi_card(kpi_frame, "Abonnés", "0", "#8B5CF6")
        kpi4.pack(side="left", fill="both", expand=True, padx=(15, 0))

        # ============================
        # SECTION BASSE - GRAPHIQUES
        # ============================
        charts_container = tk.Frame(main_container, bg="#F8F9FA")
        charts_container.pack(fill="both", expand=True)

        # Graphique gauche - Affluence par Heure
        left_chart = tk.Frame(charts_container, bg="white", relief="solid", bd=1)
        left_chart.pack(side="left", fill="both", expand=True, padx=(0, 15))

        left_content = tk.Frame(left_chart, bg="white")
        left_content.pack(fill="both", expand=True, padx=30, pady=30)

        tk.Label(
            left_content,
            text="Affluence par Heure",
            font=("Segoe UI", 16, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w", pady=(0, 10))

        # Frame pour le canvas matplotlib
        self.affluence_frame = tk.Frame(left_content, bg="white", height=250)
        self.affluence_frame.pack(fill="both", expand=True)

        # Légende des heures
        hours_frame = tk.Frame(left_content, bg="white")
        hours_frame.pack(fill="x", pady=(10, 0))

        hours = ["0 h", "2 h", "4 h", "6 h", "8 h", "10 h", "12 h", "14 h", "16 h", "18 h", "20 h", "23 h"]
        for i, hour in enumerate(hours):
            tk.Label(
                hours_frame,
                text=hour,
                font=("Segoe UI", 9),
                fg="#6B7280",
                bg="white"
            ).pack(side="left", padx=(10 if i == 0 else 20, 0))

        # Graphique droite - Répartition par Accès
        right_chart = tk.Frame(charts_container, bg="white", relief="solid", bd=1)
        right_chart.pack(side="right", fill="both", expand=True, padx=(15, 0))

        right_content = tk.Frame(right_chart, bg="white")
        right_content.pack(fill="both", expand=True, padx=30, pady=30)

        tk.Label(
            right_content,
            text="Répartition par Accès",
            font=("Segoe UI", 16, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w", pady=(0, 10))

        # Frame pour le deuxième canvas
        self.repartition_frame = tk.Frame(right_content, bg="white", height=250)
        self.repartition_frame.pack(fill="both", expand=True)

        # Boutons
        btn_frame = tk.Frame(self, bg="#F8F9FA")
        btn_frame.pack(fill="x", pady=(20, 30))

        # Bouton principal
        tk.Button(
            btn_frame,
            text=" Actualiser les données",
            font=("Segoe UI", 11, "bold"),
            bg="#2563EB",
            fg="white",
            relief="flat",
            padx=30,
            pady=12,
            cursor="hand2",
            command=self.force_refresh
        ).pack(pady=(0, 10))
        
        # Boutons de test
        test_frame = tk.Frame(btn_frame, bg="#F8F9FA")
        test_frame.pack()
        
        tk.Button(
            test_frame,
            text="🧪 TEST: Simuler ajout véhicule",
            font=("Segoe UI", 9),
            bg="#8B5CF6",
            fg="white",
            relief="flat",
            padx=15,
            pady=6,
            cursor="hand2",
            command=self._test_add_vehicle
        ).pack(side="left", padx=5)
        
        tk.Button(
            test_frame,
            text="📊 TEST: Données mock",
            font=("Segoe UI", 9),
            bg="#10B981",
            fg="white",
            relief="flat",
            padx=15,
            pady=6,
            cursor="hand2",
            command=self._test_mock_data
        ).pack(side="left", padx=5)

    def _init_charts(self):
        """Initialise les graphiques matplotlib UNE FOIS"""
        # Graphique d'affluence
        self.affluence_fig = Figure(figsize=(7, 3), dpi=80, facecolor='white')
        self.affluence_ax = self.affluence_fig.add_subplot(111)
        
        # Configuration initiale avec données vides
        heures = list(range(0, 24, 2))
        self.affluence_bars = self.affluence_ax.bar(heures, [0]*12, color='#93C5FD', 
                                                   width=1.5, edgecolor='white', linewidth=1)
        
        # Configuration des axes
        self.affluence_ax.set_xticks(heures)
        self.affluence_ax.set_xticklabels([f"{h}" for h in heures], fontsize=9)
        self.affluence_ax.set_xlabel("Heure de la journée", fontsize=10)
        self.affluence_ax.set_ylim(0, 10)
        self.affluence_ax.set_yticks(range(0, 11, 2))
        self.affluence_ax.set_ylabel("Nombre de véhicules", fontsize=10)
        
        # Style
        self.affluence_ax.spines['top'].set_visible(False)
        self.affluence_ax.spines['right'].set_visible(False)
        self.affluence_ax.spines['left'].set_color('#E5E7EB')
        self.affluence_ax.spines['bottom'].set_color('#E5E7EB')
        self.affluence_ax.yaxis.grid(True, color='#F3F4F6', linestyle='-', linewidth=0.5)
        self.affluence_ax.set_axisbelow(True)
        
        self.affluence_fig.tight_layout()
        
        # Intégration dans Tkinter
        self.affluence_canvas = FigureCanvasTkAgg(self.affluence_fig, master=self.affluence_frame)
        self.affluence_canvas.draw()
        self.affluence_canvas.get_tk_widget().pack(fill="both", expand=True)
        
        # Graphique de répartition - Version barres horizontales (plus simple)
        self.repartition_fig = Figure(figsize=(7, 3), dpi=80, facecolor='white')
        self.repartition_ax = self.repartition_fig.add_subplot(111)
        
        # Données initiales
        self.repartition_labels = ['Nord', 'Sud', 'Est', 'Ouest']
        self.repartition_colors = ['#3B82F6', '#10B981', '#F59E0B', '#8B5CF6']
        initial_values = [25, 25, 25, 25]
        
        # Créer le graphique à barres horizontales
        y_pos = range(len(self.repartition_labels))
        self.repartition_bars = self.repartition_ax.barh(y_pos, initial_values, 
                                                       color=self.repartition_colors, height=0.6)
        
        # Configuration
        self.repartition_ax.set_yticks(y_pos)
        self.repartition_ax.set_yticklabels(self.repartition_labels, fontsize=10)
        self.repartition_ax.set_xlabel('Pourcentage (%)', fontsize=10)
        self.repartition_ax.set_title("Répartition par accès", fontsize=12, pad=10)
        self.repartition_ax.set_xlim(0, 100)
        
        # Ajouter les valeurs sur les barres
        self.repartition_value_texts = []
        for bar, val in zip(self.repartition_bars, initial_values):
            width = bar.get_width()
            text = self.repartition_ax.text(width + 1, bar.get_y() + bar.get_height()/2,
                                          f'{val}%', va='center', fontsize=10, fontweight='bold')
            self.repartition_value_texts.append(text)
        
        # Style
        self.repartition_ax.spines['top'].set_visible(False)
        self.repartition_ax.spines['right'].set_visible(False)
        self.repartition_ax.spines['left'].set_color('#E5E7EB')
        self.repartition_ax.spines['bottom'].set_color('#E5E7EB')
        self.repartition_ax.xaxis.grid(True, color='#F3F4F6', linestyle='-', linewidth=0.5)
        self.repartition_ax.set_axisbelow(True)
        
        self.repartition_fig.tight_layout()
        
        # Intégration dans Tkinter
        self.repartition_canvas = FigureCanvasTkAgg(self.repartition_fig, 
                                                   master=self.repartition_frame)
        self.repartition_canvas.draw()
        self.repartition_canvas.get_tk_widget().pack(fill="both", expand=True)

    def _create_kpi_card(self, parent, title, value, color):
        """Crée une carte KPI"""
        card = tk.Frame(parent, bg="white", relief="solid", bd=1)
        
        inner = tk.Frame(card, bg="white")
        inner.pack(padx=30, pady=25, fill="both", expand=True)
        
        # Titre
        tk.Label(
            inner,
            text=title,
            font=("Segoe UI", 12),
            fg="#6B7280",
            bg="white"
        ).pack(anchor="w", pady=(0, 10))
        
        # Valeur avec icône
        value_frame = tk.Frame(inner, bg="white")
        value_frame.pack(anchor="w")
        
        # Icône colorée
        icon_label = tk.Label(
            value_frame,
            text="•",
            font=("Segoe UI", 24),
            fg=color,
            bg="white"
        )
        icon_label.pack(side="left", padx=(0, 15))
        
        # Valeur
        value_label = tk.Label(
            value_frame,
            text=value,
            font=("Segoe UI", 28, "bold"),
            fg="#111827",
            bg="white"
        )
        value_label.pack(side="left")
        
        # Stocker la référence au label de valeur pour mise à jour
        if title == "Total Véhicules":
            self.var_total_vehicules = value_label
        elif title == "Revenus Totaux":
            self.var_revenus = value_label
        elif title == "Durée Moyenne":
            self.var_duree_moyenne = value_label
        elif title == "Abonnés":
            self.var_abonnes = value_label
        
        return card

    def _update_affluence_chart(self, data):
        """Met à jour le graphique d'affluence SANS le recréer"""
        # Récupérer les données réelles du rapport
        affluence_data = data.get("affluence_par_heure", [])
        
        # Si les données sont disponibles, les utiliser
        if affluence_data and len(affluence_data) >= 12:
            # Prendre une valeur sur deux pour afficher 12 points
            affluence = [affluence_data[i] for i in range(0, 24, 2)]
        else:
            # Données d'exemple
            import random
            heure_actuelle = datetime.datetime.now().hour // 2  # Index de l'heure actuelle
            affluence = [random.randint(1, 8) for _ in range(12)]
            
            # Augmenter l'affluence à l'heure actuelle
            if 0 <= heure_actuelle < 12:
                affluence[heure_actuelle] = min(10, affluence[heure_actuelle] + 2)
        
        # Mettre à jour les hauteurs des barres
        for bar, new_height in zip(self.affluence_bars, affluence):
            bar.set_height(new_height)
            
            # Changer la couleur selon la valeur
            if new_height >= 6:
                bar.set_color('#3B82F6')  # Bleu foncé
            elif new_height >= 4:
                bar.set_color('#60A5FA')  # Bleu moyen
            else:
                bar.set_color('#93C5FD')  # Bleu clair
        
        # Ajuster l'échelle Y si nécessaire
        max_val = max(affluence) if affluence else 10
        self.affluence_ax.set_ylim(0, max_val + 2)
        
        # Nettoyer les anciens labels de valeur
        for txt in self.affluence_ax.texts[:]:
            txt.remove()
        
        # Ajouter les nouveaux labels de valeur
        for bar, val in zip(self.affluence_bars, affluence):
            if val > 0:  # Afficher seulement si > 0
                height = bar.get_height()
                self.affluence_ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                                      f'{val}', ha='center', va='bottom', fontsize=9)
        
        # Redessiner seulement ce graphique
        self.affluence_canvas.draw_idle()

    def _update_repartition_chart(self, data):
        """Met à jour le graphique de répartition SANS le recréer"""
        # Récupérer les données réelles du rapport
        repartition_data = data.get("repartition_acces", {})
        
        # Si les données sont disponibles, les utiliser
        if repartition_data and isinstance(repartition_data, dict):
            repartition = [
                repartition_data.get('Nord', 0),
                repartition_data.get('Sud', 0),
                repartition_data.get('Est', 0),
                repartition_data.get('Ouest', 0)
            ]
        else:
            # Données d'exemple
            repartition = [40, 30, 20, 10]
        
        total = sum(repartition)
        
        if total > 0:
            # Convertir en pourcentages
            percentages = [(val/total)*100 for val in repartition]
        else:
            percentages = [25, 25, 25, 25]
        
        # Mettre à jour les largeurs des barres
        for bar, new_val in zip(self.repartition_bars, percentages):
            bar.set_width(new_val)
        
        # Mettre à jour les textes des valeurs
        for text, val in zip(self.repartition_value_texts, percentages):
            text.set_text(f'{int(val)}%')
            # Repositionner le texte
            text.set_x(val + 1)
        
        # Ajuster l'échelle X si nécessaire
        max_val = max(percentages) if percentages else 100
        self.repartition_ax.set_xlim(0, max_val * 1.2)
        
        # Redessiner seulement ce graphique
        self.repartition_canvas.draw_idle()

    def _refresh(self, force=False):
        """Met à jour toutes les statistiques"""
        try:
            print(f"[STATS] Début du rafraîchissement (force: {force})")
            
            # DEBUG: Afficher l'état actuel
            print(f"[STATS] État actuel - needs_refresh: {self.needs_refresh}")
            print(f"[STATS] État actuel - Compteur véhicules: {self.var_total_vehicules.cget('text')}")
            
            # Vérifier si le contrôleur existe
            if hasattr(self.gui, 'stats_controller'):
                print(f"[STATS] Contrôleur trouvé: {self.gui.stats_controller}")
                
                try:
                    # Récupérer les données du contrôleur
                    rapport = self.gui.stats_controller.generer_rapport()
                    print(f"[STATS] Données du contrôleur reçues (type: {type(rapport)})")
                    
                    if isinstance(rapport, dict):
                        print(f"[STATS] Clés disponibles: {list(rapport.keys())}")
                    else:
                        print(f"[STATS] Données non-dictionnaire: {rapport}")
                        rapport = self._get_mock_data()
                        
                except Exception as e:
                    print(f"[STATS ERREUR] Échec de generer_rapport(): {e}")
                    import traceback
                    traceback.print_exc()
                    rapport = self._get_mock_data()
            else:
                print("[STATS] Pas de contrôleur - utilisation données mock")
                rapport = self._get_mock_data()
            
            print(f"[STATS] Données reçues: Total véhicules = {rapport.get('total_vehicules', 0)}")
            print(f"[STATS] Revenus totaux = {rapport.get('revenus_totaux', 0):.2f}€")
            
            # Mettre à jour les KPI
            self.var_total_vehicules.config(
                text=str(rapport.get("total_vehicules", 0))
            )
            self.var_revenus.config(
                text=f"{rapport.get('revenus_totaux', 0):.2f}€"
            )
            self.var_duree_moyenne.config(
                text=f"{rapport.get('duree_moyenne', 0):.1f}h"
            )
            self.var_abonnes.config(
                text=str(rapport.get('nb_abonnes', 0))
            )
            
            # Mettre à jour les graphiques SANS les détruire
            self._update_affluence_chart(rapport)
            self._update_repartition_chart(rapport)
            
            # Mettre en cache
            self.last_data = rapport
            self.last_refresh_time = datetime.datetime.now()
            
            print("[STATS] Rafraîchissement terminé avec succès")
            
        except Exception as e:
            print(f"[STATS ERREUR] Impossible de rafraîchir les stats: {e}")
            import traceback
            traceback.print_exc()
            # En cas d'erreur, utiliser des valeurs par défaut
            self.var_total_vehicules.config(text="0")
            self.var_revenus.config(text="0.00€")
            self.var_duree_moyenne.config(text="0.0h")
            self.var_abonnes.config(text="0")

    def _get_mock_data(self):
        """Génère des données mock pour les tests"""
        import random
        
        # Simuler des données dynamiques
        heure_actuelle = datetime.datetime.now().hour
        
        # Affluence par heure
        affluence_par_heure = []
        for i in range(24):
            # Pic aux heures de pointe
            if 8 <= i <= 9 or 17 <= i <= 18:
                base = random.randint(10, 20)
            elif 10 <= i <= 16:
                base = random.randint(5, 15)
            else:
                base = random.randint(0, 5)
            
            # Augmenter l'heure actuelle
            if i == heure_actuelle:
                base += random.randint(1, 3)
            
            affluence_par_heure.append(max(0, base))
        
        # Répartition par accès
        total = random.randint(100, 200)
        nord = random.randint(20, 40)
        sud = random.randint(20, 40)
        est = random.randint(15, 35)
        ouest = total - nord - sud - est
        
        return {
            'total_vehicules': random.randint(50, 200),
            'revenus_totaux': random.uniform(500, 2000),
            'duree_moyenne': random.uniform(1.5, 4.5),
            'nb_abonnes': random.randint(50, 150),
            'affluence_par_heure': affluence_par_heure,
            'repartition_acces': {
                'Nord': nord,
                'Sud': sud,
                'Est': est,
                'Ouest': max(0, ouest)
            }
        }
    
    # ============================
    # MÉTHODES DE TEST
    # ============================
    
    def _test_add_vehicle(self):
        """Teste l'ajout d'un véhicule"""
        print("\n" + "="*50)
        print("[STATS TEST] TEST: Simuler l'ajout d'un véhicule")
        print("="*50)
        
        # Simuler l'événement
        self.on_event('vehicle_added', {
            'immatriculation': 'TEST-123',
            'place': 'P0-01',
            'type_vehicule': 'Voiture',
            'acces': 'Nord',
            'heure_entree': datetime.datetime.now().strftime("%H:%M")
        })
        
        # Forcer le rafraîchissement
        self.force_refresh()
    
    def _test_mock_data(self):
        """Teste avec des données mock"""
        print("\n" + "="*50)
        print("[STATS TEST] TEST: Forcer données mock")
        print("="*50)
        
        # Utiliser uniquement les données mock
        rapport = self._get_mock_data()
        
        # Mettre à jour l'affichage
        self.var_total_vehicules.config(text=str(rapport['total_vehicules']))
        self.var_revenus.config(text=f"{rapport['revenus_totaux']:.2f}€")
        self.var_duree_moyenne.config(text=f"{rapport['duree_moyenne']:.1f}h")
        self.var_abonnes.config(text=str(rapport['nb_abonnes']))
        
        # Mettre à jour les graphiques
        self._update_affluence_chart(rapport)
        self._update_repartition_chart(rapport)
        
        print(f"[STATS TEST] Données mock appliquées: {rapport['total_vehicules']} véhicules")
    
    # ============================
    # MÉTHODES POUR LE PATTERN OBSERVER
    # ============================
    
    def on_event(self, event_type, data=None):
        """Réagit aux événements (Pattern Observer)"""
        print(f"\n[STATS OBSERVER] Événement reçu: {event_type}")
        
        if event_type == 'vehicle_added':
            print(f"[STATS OBSERVER]  NOUVEAU VÉHICULE AJOUTÉ ")
            print(f"[STATS OBSERVER] Données: {data}")
            
            # Afficher le compteur actuel
            current_count = self.var_total_vehicules.cget("text")
            print(f"[STATS OBSERVER] Compteur actuel avant: {current_count}")
            
            # Incrémenter localement
            self._increment_vehicle_count()
            
            # Afficher le nouveau compteur
            new_count = self.var_total_vehicules.cget("text")
            print(f"[STATS OBSERVER] Compteur après incrémentation: {new_count}")
            
            # Marquer que les statistiques doivent être rafraîchies
            self.needs_refresh = True
            print(f"[STATS OBSERVER] Flag needs_refresh activé: {self.needs_refresh}")
            
        elif event_type == 'stats_needs_refresh':
            print("[STATS OBSERVER]  Rafraîchissement nécessaire détecté")
            self.needs_refresh = True
            
        elif event_type == 'refresh_stats':
            print("[STATS OBSERVER]  Rafraîchissement demandé")
            self.needs_refresh = True
        
        else:
            print(f"[STATS OBSERVER] Autre événement reçu: {event_type}")
    
    def _increment_vehicle_count(self):
        """Incrémente le compteur de véhicules localement"""
        try:
            # Récupérer la valeur actuelle
            current_text = self.var_total_vehicules.cget("text")
            
            # Convertir en entier
            try:
                current_count = int(current_text)
            except ValueError:
                current_count = 0
                print(f"[STATS] Conversion valeur échouée: '{current_text}' → 0")
            
            # Incrémenter
            new_count = current_count + 1
            
            # Mettre à jour l'affichage
            self.var_total_vehicules.config(text=str(new_count))
            
            print(f"[STATS] Compteur véhicules incrémenté: {current_count} → {new_count}")
            
        except Exception as e:
            print(f"[STATS ERREUR] Impossible d'incrémenter le compteur: {e}")
    
    # ============================
    # AUTO REFRESH AMÉLIORÉ
    # ============================
    
    def _start_auto_refresh(self):
        """Lance le rafraîchissement automatique"""
        print("[STATS] Démarrage du rafraîchissement automatique (toutes les 5s)")
        self._auto_refresh()

    def _auto_refresh(self):
        """Rafraîchit les stats périodiquement"""
        # Vérifier si un rafraîchissement est nécessaire
        if self.needs_refresh:
            print("\n[STATS AUTO]  Rafraîchissement nécessaire détecté")
            self._refresh()
            self.needs_refresh = False
            print(f"[STATS AUTO] Flag needs_refresh réinitialisé: {self.needs_refresh}")
        else:
            # Rafraîchissement normal
            self._refresh()
        
        # Planifier le prochain rafraîchissement
        self.after(5000, self._auto_refresh)  # 5 secondes
    
    def force_refresh(self):
        """Force le rafraîchissement des statistiques"""
        print("\n[STATS]  FORÇAGE du rafraîchissement manuel")
        self.needs_refresh = True
        self._refresh()