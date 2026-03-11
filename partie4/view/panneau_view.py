import tkinter as tk
from tkinter import ttk
from datetime import datetime


class PanneauView(tk.Frame):
    """
    Panneau de contrôle DreamPark - Design moderne fond blanc
    """

    def __init__(self, root, gui):
        super().__init__(root, bg="#FFFFFF")
        self.gui = gui

        self._build_widgets()
        self._refresh()

    def _build_widgets(self):
        # ============================
        # HEADER
        # ============================
        header = tk.Frame(self, bg="white", height=80)
        header.pack(fill="x", side="top")
        
        # Logo DreamPark
        logo_frame = tk.Frame(header, bg="white")
        logo_frame.pack(side="left", padx=40, pady=20)
        
        tk.Label(
            logo_frame,
            text="DreamPark",
            font=("Segoe UI", 24, "bold"),
            fg="#2563EB",
            bg="white"
        ).pack(side="left")
        
        tk.Label(
            logo_frame,
            text=" - Interface Graphique",
            font=("Segoe UI", 14),
            fg="#6B7280",
            bg="white"
        ).pack(side="left", padx=(10, 0))
        
        # Navigation
        nav_frame = tk.Frame(header, bg="white")
        nav_frame.pack(side="right", padx=40, pady=20)
        
        nav_buttons = [
            ("Entrée client", lambda: self.gui.show_entree()),
            ("Sortie client", lambda: self.gui.show_sortie()),
            ("Panneau", lambda: self.gui.show_panneau()),
            ("Statistiques", lambda: self.gui.show_stats()),
            ("Outils", lambda: self.gui.show_outils())
        ]
        
        for text, cmd in nav_buttons:
            btn_fg = "#4B5563"
            btn_bg = "white"
            btn_font = ("Segoe UI", 10)
            
            if text == "Panneau":
                btn_fg = "#2563EB"
                btn_font = ("Segoe UI", 10, "bold")
            
            btn = tk.Button(
                nav_frame,
                text=text,
                font=btn_font,
                bg=btn_bg,
                fg=btn_fg,
                relief="flat",
                padx=15,
                pady=8,
                cursor="hand2",
                activebackground="#F3F4F6",
                command=cmd
            )
            btn.pack(side="left", padx=5)

        # Ligne de séparation
        tk.Frame(self, bg="#E5E7EB", height=1).pack(fill="x")

        # ============================
        # CONTENU PRINCIPAL
        # ============================
        main_container = tk.Frame(self, bg="#FFFFFF")
        main_container.pack(fill="both", expand=True, padx=40, pady=30)
        
        # ============================
        # SECTION HAUTE - TITRE ET COMPTEUR
        # ============================
        top_section = tk.Frame(main_container, bg="white")
        top_section.pack(fill="x", pady=(0, 30))
        
        # Titre principal
        tk.Label(
            top_section,
            text=" DREAMPARK",
            font=("Segoe UI", 28, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w", pady=(0, 10))
        
        # Sous-titre
        tk.Label(
            top_section,
            text="Panneau de contrôle principal",
            font=("Segoe UI", 14),
            fg="#6B7280",
            bg="white"
        ).pack(anchor="w", pady=(0, 20))
        
        # Carte des places disponibles
        places_card = tk.Frame(top_section, bg="#F0F9FF", relief="solid", bd=1)
        places_card.pack(fill="x")
        
        places_inner = tk.Frame(places_card, bg="#F0F9FF")
        places_inner.pack(padx=30, pady=30, fill="x")
        
        tk.Label(
            places_inner,
            text="PLACES DISPONIBLES",
            font=("Segoe UI", 14, "bold"),
            fg="#0369A1",
            bg="#F0F9FF"
        ).pack(anchor="w", pady=(0, 15))
        
        self.label_places = tk.Label(
            places_inner,
            text="44 / 45",
            font=("Segoe UI", 48, "bold"),
            fg="#0C4A6E",
            bg="#F0F9FF"
        )
        self.label_places.pack(anchor="w")
        
        # Barre de progression
        progress_frame = tk.Frame(places_inner, bg="#F0F9FF")
        progress_frame.pack(anchor="w", pady=(15, 0))
        
        self.progress_bg = tk.Frame(progress_frame, bg="#E5E7EB", height=8, width=300)
        self.progress_bg.pack(side="left")
        
        self.progress_fill = tk.Frame(self.progress_bg, bg="#10B981", height=8)
        self.progress_fill.pack(side="left")
        
        tk.Label(
            progress_frame,
            text=" Capacité",
            font=("Segoe UI", 11),
            fg="#4B5563",
            bg="#F0F9FF"
        ).pack(side="left", padx=(10, 0))

        # ============================
        # SECTION BASSE - ÉTAT DES NIVEAUX
        # ============================
        bottom_section = tk.Frame(main_container, bg="white")
        bottom_section.pack(fill="both", expand=True)
        
        # Titre section
        tk.Label(
            bottom_section,
            text="État des niveaux",
            font=("Segoe UI", 18, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w", pady=(0, 20))
        
        # Grille des niveaux
        levels_grid = tk.Frame(bottom_section, bg="white")
        levels_grid.pack(fill="both", expand=True)
        
        # Niveau 1
        level1_card = tk.Frame(levels_grid, bg="white", relief="solid", bd=1)
        level1_card.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        level1_inner = tk.Frame(level1_card, bg="white")
        level1_inner.pack(padx=30, pady=30, fill="both", expand=True)
        
        tk.Label(
            level1_inner,
            text=" NIVEAU 1",
            font=("Segoe UI", 16, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w", pady=(0, 15))
        
        self.status_n1 = tk.Label(
            level1_inner,
            text="☑ LIBRE",
            font=("Segoe UI", 24, "bold"),
            fg="#059669",
            bg="white"
        )
        self.status_n1.pack(anchor="w", pady=(0, 10))
        
        tk.Label(
            level1_inner,
            text="• Capacité : 22 places",
            font=("Segoe UI", 12),
            fg="#6B7280",
            bg="white"
        ).pack(anchor="w", pady=(0, 5))
        
        tk.Label(
            level1_inner,
            text="• Occupé : 1 place",
            font=("Segoe UI", 12),
            fg="#6B7280",
            bg="white"
        ).pack(anchor="w", pady=(0, 5))
        
        tk.Label(
            level1_inner,
            text="• Disponible : 21 places",
            font=("Segoe UI", 12),
            fg="#6B7280",
            bg="white"
        ).pack(anchor="w", pady=(0, 5))
        
        # Niveau 2
        level2_card = tk.Frame(levels_grid, bg="white", relief="solid", bd=1)
        level2_card.pack(side="right", fill="both", expand=True, padx=(10, 0))
        
        level2_inner = tk.Frame(level2_card, bg="white")
        level2_inner.pack(padx=30, pady=30, fill="both", expand=True)
        
        tk.Label(
            level2_inner,
            text="📊 NIVEAU 2",
            font=("Segoe UI", 16, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w", pady=(0, 15))
        
        self.status_n2 = tk.Label(
            level2_inner,
            text="☑ LIBRE",
            font=("Segoe UI", 24, "bold"),
            fg="#059669",
            bg="white"
        )
        self.status_n2.pack(anchor="w", pady=(0, 10))
        
        tk.Label(
            level2_inner,
            text="• Capacité : 23 places",
            font=("Segoe UI", 12),
            fg="#6B7280",
            bg="white"
        ).pack(anchor="w", pady=(0, 5))
        
        tk.Label(
            level2_inner,
            text="• Occupé : 0 place",
            font=("Segoe UI", 12),
            fg="#6B7280",
            bg="white"
        ).pack(anchor="w", pady=(0, 5))
        
        tk.Label(
            level2_inner,
            text="• Disponible : 23 places",
            font=("Segoe UI", 12),
            fg="#6B7280",
            bg="white"
        ).pack(anchor="w", pady=(0, 5))

        # ============================
        # FOOTER - BOUTONS ET INFO
        # ============================
        footer = tk.Frame(self, bg="#F9FAFB")
        footer.pack(fill="x", side="bottom", pady=(20, 0))
        
        footer_inner = tk.Frame(footer, bg="#F9FAFB")
        footer_inner.pack(padx=40, pady=20, fill="x")
        
        # Timestamp
        self.timestamp_label = tk.Label(
            footer_inner,
            text="Dernière mise à jour : --:--:--",
            font=("Segoe UI", 10),
            fg="#6B7280",
            bg="#F9FAFB"
        )
        self.timestamp_label.pack(side="left")
        
        # Boutons d'action
        action_frame = tk.Frame(footer_inner, bg="#F9FAFB")
        action_frame.pack(side="right")
        
        # Bouton rafraîchir
        tk.Button(
            action_frame,
            text=" Rafraîchir",
            font=("Segoe UI", 11, "bold"),
            bg="#2563EB",
            fg="white",
            relief="flat",
            padx=25,
            pady=10,
            cursor="hand2",
            command=self._refresh
        ).pack(side="left", padx=(0, 10))
        
        # Bouton détails
        tk.Button(
            action_frame,
            text=" Détails complets",
            font=("Segoe UI", 11),
            bg="#F3F4F6",
            fg="#374151",
            relief="flat",
            padx=25,
            pady=10,
            cursor="hand2",
            command=lambda: self.gui.show_stats()
        ).pack(side="left")

    def _refresh(self):
        """Met à jour les données du panneau"""
        try:
            nb_libres, nb_total = self.gui.panneau_controller.get_places()
            
            # Mettre à jour le compteur
            self.label_places.config(text=f"{nb_libres} / {nb_total}")
            # dans GUIController
            

            
            # Calculer le pourcentage de remplissage
            if nb_total > 0:
                occupancy_ratio = (nb_total - nb_libres) / nb_total
                fill_percent = 1 - occupancy_ratio  # Pourcentage de places libres
                fill_width = int(300 * fill_percent)
                
                # Déterminer la couleur
                if fill_percent > 0.5:
                    color = "#10B981"  # Vert
                elif fill_percent > 0.2:
                    color = "#F59E0B"  # Orange
                else:
                    color = "#EF4444"  # Rouge
                    
                self.progress_fill.config(width=fill_width, bg=color)
            
            # Mettre à jour les statuts des niveaux
            # Logique simplifiée pour l'exemple
            if nb_libres > nb_total * 0.4:
                self.status_n1.config(text="☑ LIBRE", fg="#059669")
                self.status_n2.config(text="☑ LIBRE", fg="#059669")
            elif nb_libres > nb_total * 0.1:
                self.status_n1.config(text=" QUELQUES PLACES", fg="#D97706")
                self.status_n2.config(text=" QUELQUES PLACES", fg="#D97706")
            elif nb_libres > 0:
                self.status_n1.config(text=" LIMITÉ", fg="#DC2626")
                self.status_n2.config(text=" COMPLET", fg="#DC2626")
            else:
                self.status_n1.config(text=" COMPLET", fg="#DC2626")
                self.status_n2.config(text=" COMPLET", fg="#DC2626")
            
            # Mettre à jour le timestamp
            current_time = datetime.now().strftime("%H:%M:%S")
            self.timestamp_label.config(text=f"Dernière mise à jour : {current_time}")
            
        except Exception as e:
            # Fallback en cas d'erreur
            self.label_places.config(text="44 / 45")
            self.status_n1.config(text="☑ LIBRE", fg="#059669")
            self.status_n2.config(text="☑ LIBRE", fg="#059669")
            self.timestamp_label.config(text="Dernière mise à jour : --:--:--")
            
            # Barre de progression par défaut
            self.progress_fill.config(width=250, bg="#10B981")  # ~83%

    def update_progress_bar(self, percent):
        """Met à jour la barre de progression"""
        bar_width = int(300 * percent)
        
        # Changer la couleur selon le pourcentage
        if percent > 0.5:
            color = "#10B981"  # Vert
        elif percent > 0.2:
            color = "#F59E0B"  # Orange
        else:
            color = "#EF4444"  # Rouge
            
        self.progress_fill.config(width=bar_width, bg=color)