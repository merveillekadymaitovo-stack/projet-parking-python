import tkinter as tk
from tkinter import ttk, messagebox
import datetime
import re


class EntreeView(tk.Frame):
    """
    Vue d'entrée véhicule - Design professionnel avec progression par étapes
    """

    def __init__(self, root, gui):
        super().__init__(root, bg="#F8F9FA")
        self.gui = gui
        self.current_step = 1
        self._build_widgets()

    def _build_widgets(self):
        # ============================
        # HEADER
        # ============================
        header = tk.Frame(self, bg="white", height=120)
        header.pack(fill="x", side="top")
        
        # Titre
        tk.Label(
            header,
            text="Entrée d'un véhicule",
            font=("Segoe UI", 20, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w", padx=50, pady=(25, 5))
        
        tk.Label(
            header,
            text="Veuillez renseigner les informations nécessaires à l'enregistrement",
            font=("Segoe UI", 11),
            fg="#6B7280",
            bg="white"
        ).pack(anchor="w", padx=50, pady=(0, 20))
        
        # Barre de progression
        progress_bar = tk.Frame(header, bg="white")
        progress_bar.pack(fill="x", padx=50, pady=(0, 20))
        
        self.progress_circles = []
        steps = ["Type", "Client", "Véhicule", "Services", "Paiement"]
        
        for i, step in enumerate(steps, 1):
            frame = tk.Frame(progress_bar, bg="white")
            frame.pack(side="left", expand=True)
            
            # Cercle de progression
            circle_bg = tk.Frame(frame, bg="white")
            circle_bg.pack()
            
            circle = tk.Label(
                circle_bg,
                text=str(i),
                font=("Segoe UI", 12, "bold"),
                fg="white",
                bg="#2563EB",
                width=4,
                height=1,
                relief="flat",
                bd=0
            )
            circle.pack(pady=(0, 5))
            
            # Ligne de connexion (sauf pour le dernier)
            if i < len(steps):
                line = tk.Frame(circle_bg, bg="#E5E7EB", height=2, width=20)
                line.place(relx=0.8, rely=0.45, anchor="w")
            
            # Texte de l'étape
            tk.Label(
                frame,
                text=step,
                font=("Segoe UI", 9),
                fg="#374151",
                bg="white"
            ).pack()
            
            self.progress_circles.append(circle)
        
        # Ligne de séparation
        tk.Frame(header, bg="#E5E7EB", height=2).pack(fill="x")

        # ============================
        # CONTENU PRINCIPAL
        # ============================
        main_container = tk.Frame(self, bg="#F8F9FA")
        main_container.pack(fill="both", expand=True, padx=30, pady=30)
        
        # Conteneur avec ombre (simulée avec bordure)
        main = tk.Frame(main_container, bg="white", relief="solid", bd=1)
        main.pack(fill="both", expand=True)

        # ============================
        # ÉTAPE 1 - Type de client
        # ============================
        self.step1 = tk.Frame(main, bg="white")
        
        step1_content = tk.Frame(self.step1, bg="white")
        step1_content.pack(fill="both", expand=True, padx=50, pady=40)
        
        # Titre de l'étape
        tk.Label(
            step1_content,
            text="Type de client",
            font=("Segoe UI", 18, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w", pady=(0, 8))
        
        tk.Label(
            step1_content,
            text="Sélectionnez le type de client",
            font=("Segoe UI", 11),
            fg="#6B7280",
            bg="white"
        ).pack(anchor="w", pady=(0, 30))
        
        # Options de type de client
        self.type_client = tk.StringVar(value="visiteur")
        
        # Option Visiteur
        opt1 = tk.Frame(step1_content, bg="#F3F4F6", relief="solid", bd=1)
        opt1.pack(fill="x", pady=8)
        
        inner1 = tk.Frame(opt1, bg="#F3F4F6")
        inner1.pack(padx=25, pady=20, fill="x")
        
        rb1 = tk.Radiobutton(
            inner1,
            text="",
            value="visiteur",
            variable=self.type_client,
            bg="#F3F4F6",
            activebackground="#F3F4F6",
            selectcolor="#FAFAFA"
        )
        rb1.pack(side="left")
        
        text_frame1 = tk.Frame(inner1, bg="#F3F4F6")
        text_frame1.pack(side="left", padx=15, fill="x", expand=True)
        
        tk.Label(
            text_frame1,
            text="Visiteur",
            font=("Segoe UI", 13, "bold"),
            fg="#111827",
            bg="#F3F4F6"
        ).pack(anchor="w")
        
        tk.Label(
            text_frame1,
            text="Client occasionnel",
            font=("Segoe UI", 11),
            fg="#6B7280",
            bg="#F3F4F6"
        ).pack(anchor="w")
        
        # Option Abonné
        opt2 = tk.Frame(step1_content, bg="#F3F4F6", relief="solid", bd=1)
        opt2.pack(fill="x", pady=8)
        
        inner2 = tk.Frame(opt2, bg="#F3F4F6")
        inner2.pack(padx=25, pady=20, fill="x")
        
        rb2 = tk.Radiobutton(
            inner2,
            text="",
            value="abonne",
            variable=self.type_client,
            bg="#F3F4F6",
            activebackground="#F3F4F6",
            selectcolor="#FFFFFF"
        )
        rb2.pack(side="left")
        
        text_frame2 = tk.Frame(inner2, bg="#F3F4F6")
        text_frame2.pack(side="left", padx=15, fill="x", expand=True)
        
        tk.Label(
            text_frame2,
            text="Abonné",
            font=("Segoe UI", 13, "bold"),
            fg="#111827",
            bg="#F3F4F6"
        ).pack(anchor="w")
        
        tk.Label(
            text_frame2,
            text="Client avec abonnement actif",
            font=("Segoe UI", 11),
            fg="#6B7280",
            bg="#F3F4F6"
        ).pack(anchor="w")
        
        # Bouton Continuer
        btn_frame = tk.Frame(step1_content, bg="white")
        btn_frame.pack(fill="x", pady=(40, 0))
        
        tk.Button(
            btn_frame,
            text="Continuer →",
            font=("Segoe UI", 11, "bold"),
            bg="#2563EB",
            fg="white",
            relief="flat",
            padx=30,
            pady=12,
            cursor="hand2",
            command=self._validate_step1
        ).pack(side="right")

        # ============================
        # ÉTAPE 2 - Informations client
        # ============================
        self.step2 = tk.Frame(main, bg="white")
        
        step2_content = tk.Frame(self.step2, bg="white")
        step2_content.pack(fill="both", expand=True, padx=50, pady=40)
        
        tk.Label(
            step2_content,
            text="Informations client",
            font=("Segoe UI", 18, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w", pady=(0, 30))
        
        # Variables
        self.var_nom = tk.StringVar()
        self.var_prenom = tk.StringVar()
        self.var_tel = tk.StringVar()
        self.var_adresse = tk.StringVar()
        self.var_num_abonnement = tk.StringVar()

        # Champs de saisie - LABELS À GAUCHE, CHAMPS À DROITE
        self._input_field(step2_content, "Nom *", self.var_nom, 0)
        self._input_field(step2_content, "Prénom", self.var_prenom, 1)
        self._input_field(step2_content, "Téléphone", self.var_tel, 2)
        self._input_field(step2_content, "Adresse", self.var_adresse, 3)
        
        # Ligne séparatrice
        separator = tk.Frame(step2_content, bg="#E5E7EB", height=2)
        separator.pack(fill="x", pady=20)
        
        # Champ abonnement (CACHÉ par défaut) - LABEL À GAUCHE, CHAMP À DROITE
        self.abo_frame = tk.Frame(step2_content, bg="white")
        self._create_input_field(self.abo_frame, "N° abonnement *", self.var_num_abonnement)
        self.abo_frame.pack_forget()  # Caché au début
        
        # Boutons de navigation
        btn_frame2 = tk.Frame(step2_content, bg="white")
        btn_frame2.pack(fill="x", pady=(40, 0))
        
        tk.Button(
            btn_frame2,
            text="← Retour",
            font=("Segoe UI", 10),
            bg="#F3F4F6",
            fg="#374151",
            relief="flat",
            padx=25,
            pady=10,
            cursor="hand2",
            command=lambda: self._go_step(1)
        ).pack(side="left")
        
        tk.Button(
            btn_frame2,
            text="Continuer →",
            font=("Segoe UI", 11, "bold"),
            bg="#2563EB",
            fg="white",
            relief="flat",
            padx=30,
            pady=12,
            cursor="hand2",
            command=self._validate_step2
        ).pack(side="right")

        # ============================
        # ÉTAPE 3 - Informations véhicule
        # ============================
        self.step3 = tk.Frame(main, bg="white")
        
        step3_content = tk.Frame(self.step3, bg="white")
        step3_content.pack(fill="both", expand=True, padx=50, pady=40)
        
        tk.Label(
            step3_content,
            text="Informations du véhicule",
            font=("Segoe UI", 18, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w", pady=(0, 30))
        
        # Variables
        self.var_immat = tk.StringVar()
        self.var_long = tk.StringVar()
        self.var_haut = tk.StringVar()

        # Champs de saisie - LABELS À GAUCHE, CHAMPS À DROITE
        self._input_field(step3_content, "Immatriculation (obligatoire)*", self.var_immat, 0)
        self._input_field(step3_content, "Longueur du véhicule (m)*", self.var_long, 1)
        self._input_field(step3_content, "Hauteur du véhicule (m) *", self.var_haut, 2)
        
        # Boutons de navigation
        btn_frame3 = tk.Frame(step3_content, bg="white")
        btn_frame3.pack(fill="x", pady=(40, 0))
        
        tk.Button(
            btn_frame3,
            text="← Retour",
            font=("Segoe UI", 10),
            bg="#F3F4F6",
            fg="#374151",
            relief="flat",
            padx=25,
            pady=10,
            cursor="hand2",
            command=lambda: self._go_step(2)
        ).pack(side="left")
        
        tk.Button(
            btn_frame3,
            text="Continuer →",
            font=("Segoe UI", 11, "bold"),
            bg="#2563EB",
            fg="white",
            relief="flat",
            padx=30,
            pady=12,
            cursor="hand2",
            command=self._validate_step3
        ).pack(side="right")

        # ============================
        # ÉTAPE 4 - Services
        # ============================
        self.step4 = tk.Frame(main, bg="white")
        
        step4_content = tk.Frame(self.step4, bg="white")
        step4_content.pack(fill="both", expand=True, padx=50, pady=40)
        
        tk.Label(
            step4_content,
            text="Services & options",
            font=("Segoe UI", 18, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w", pady=(0, 30))
        
        # Variables
        self.var_livraison = tk.BooleanVar()
        self.var_entretien = tk.BooleanVar()
        self.var_maintenance = tk.BooleanVar()
        self.var_pack = tk.BooleanVar()

        # Cases à cocher
        self._checkbox_field(step4_content, "  Livraison", self.var_livraison, self._toggle_livr)
        
        # Sous-formulaire livraison (caché par défaut)
        self.livr_container = tk.Frame(step4_content, bg="#F8F9FA", relief="solid", bd=1)
        livr_inner = tk.Frame(self.livr_container, bg="#F8F9FA")
        livr_inner.pack(padx=25, pady=20, fill="x")
        
        self.var_livr_adr = tk.StringVar()
        self.var_livr_hr = tk.StringVar()
        
        # Champs livraison aussi avec labels à gauche
        self._create_input_field(livr_inner, "Adresse livraison *", self.var_livr_adr)
        self._create_input_field(livr_inner, "Heure *", self.var_livr_hr)
        
        self.livr_container.pack_forget()
        
        # Autres services
        self._checkbox_field(step4_content, "  Entretien", self.var_entretien)
        self._checkbox_field(step4_content, "  Maintenance", self.var_maintenance)
        self._checkbox_field(step4_content, "  Pack garanti", self.var_pack)
        
        # Boutons de navigation
        btn_frame4 = tk.Frame(step4_content, bg="white")
        btn_frame4.pack(fill="x", pady=(40, 0))
        
        tk.Button(
            btn_frame4,
            text="← Retour",
            font=("Segoe UI", 10),
            bg="#F3F4F6",
            fg="#374151",
            relief="flat",
            padx=25,
            pady=10,
            cursor="hand2",
            command=lambda: self._go_step(3)
        ).pack(side="left")
        
        tk.Button(
            btn_frame4,
            text="Continuer →",
            font=("Segoe UI", 11, "bold"),
            bg="#2563EB",
            fg="white",
            relief="flat",
            padx=30,
            pady=12,
            cursor="hand2",
            command=self._validate_step4
        ).pack(side="right")

        # ============================
        # ÉTAPE 5 - Paiement
        # ============================
        self.step5 = tk.Frame(main, bg="white")
        
        step5_content = tk.Frame(self.step5, bg="white")
        step5_content.pack(fill="both", expand=True, padx=50, pady=40)
        
        tk.Label(
            step5_content,
            text="Mode de paiement",
            font=("Segoe UI", 18, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w", pady=(0, 30))
        
        self.var_paiement = tk.StringVar(value="CB")
        
        # Option Carte bancaire
        pay1 = tk.Frame(step5_content, bg="#F3F4F6", relief="solid", bd=1)
        pay1.pack(fill="x", pady=8)
        
        pay1_inner = tk.Frame(pay1, bg="#F3F4F6")
        pay1_inner.pack(padx=25, pady=20, fill="x")
        
        rb_pay1 = tk.Radiobutton(
            pay1_inner,
            text="",
            value="CB",
            variable=self.var_paiement,
            bg="#F3F4F6",
            activebackground="#F3F4F6",
            selectcolor="#2563EB"
        )
        rb_pay1.pack(side="left")
        
        tk.Label(
            pay1_inner,
            text="💳  Carte bancaire",
            font=("Segoe UI", 13, "bold"),
            fg="#111827",
            bg="#F3F4F6"
        ).pack(side="left", padx=15)
        
        # Option Espèces
        pay2 = tk.Frame(step5_content, bg="#F3F4F6", relief="solid", bd=1)
        pay2.pack(fill="x", pady=8)
        
        pay2_inner = tk.Frame(pay2, bg="#F3F4F6")
        pay2_inner.pack(padx=25, pady=20, fill="x")
        
        rb_pay2 = tk.Radiobutton(
            pay2_inner,
            text="",
            value="ESPECES",
            variable=self.var_paiement,
            bg="#F3F4F6",
            activebackground="#F3F4F6",
            selectcolor="#2563EB"
        )
        rb_pay2.pack(side="left")
        
        tk.Label(
            pay2_inner,
            text="  Espèces",
            font=("Segoe UI", 13, "bold"),
            fg="#111827",
            bg="#F3F4F6"
        ).pack(side="left", padx=15)
        
        # Boutons de navigation
        btn_frame5 = tk.Frame(step5_content, bg="white")
        btn_frame5.pack(fill="x", pady=(40, 0))
        
        tk.Button(
            btn_frame5,
            text="← Retour",
            font=("Segoe UI", 10),
            bg="#F3F4F6",
            fg="#374151",
            relief="flat",
            padx=25,
            pady=10,
            cursor="hand2",
            command=lambda: self._go_step(4)
        ).pack(side="left")
        
        tk.Button(
            btn_frame5,
            text="✓ Valider l'entrée",
            font=("Segoe UI", 11, "bold"),
            bg="#10B981",
            fg="white",
            relief="flat",
            padx=30,
            pady=12,
            cursor="hand2",
            command=self._validate_step5
        ).pack(side="right")

        # ============================
        # ÉTAPE 6 - Confirmation
        # ============================
        self.step6 = tk.Frame(main, bg="white")
        
        step6_content = tk.Frame(self.step6, bg="white")
        step6_content.pack(fill="both", expand=True, padx=50, pady=40)
        
        # Icône de succès
        tk.Label(
            step6_content,
            text="✓",
            font=("Segoe UI", 72, "bold"),
            fg="#10B981",
            bg="white"
        ).pack(pady=(20, 15))
        
        # Titre succès
        tk.Label(
            step6_content,
            text="Enregistrement réussi !",
            font=("Segoe UI", 22, "bold"),
            fg="#111827",
            bg="white"
        ).pack()
        
        # Sous-titre
        tk.Label(
            step6_content,
            text="Le véhicule a été enregistré avec succès",
            font=("Segoe UI", 12),
            fg="#6B7280",
            bg="white"
        ).pack(pady=(5, 30))
        
        # Ticket de confirmation
        ticket_frame = tk.Frame(step6_content, bg="#F9FAFB", relief="solid", bd=1)
        ticket_frame.pack(fill="both", expand=True, pady=(0, 30))
        
        self.result = tk.Text(
            ticket_frame,
            height=12,
            font=("Consolas", 10),
            bg="#F9FAFB",
            fg="#111827",
            relief="flat",
            padx=20,
            pady=20,
            wrap="word"
        )
        self.result.pack(fill="both", expand=True)
        self.result.config(state="disabled")
        
        # Boutons finaux
        btn_frame6 = tk.Frame(step6_content, bg="white")
        btn_frame6.pack(fill="x")
        
        tk.Button(
            btn_frame6,
            text="← Retour accueil",
            font=("Segoe UI", 10),
            bg="#F3F4F6",
            fg="#374151",
            relief="flat",
            padx=25,
            pady=10,
            cursor="hand2",
            command=lambda: self.gui.show_panneau()
        ).pack(side="left")
        
        tk.Button(
            btn_frame6,
            text="🔄 Nouvel enregistrement",
            font=("Segoe UI", 11, "bold"),
            bg="#2563EB",
            fg="white",
            relief="flat",
            padx=30,
            pady=12,
            cursor="hand2",
            command=self._reset
        ).pack(side="right")

        # Afficher la première étape
        self._update_view()

    def _create_input_field(self, parent, label, var):
        """Crée un champ de saisie dans le parent donné avec label à gauche"""
        frame = tk.Frame(parent, bg=parent["bg"])
        
        # Label à gauche
        tk.Label(
            frame,
            text=label,
            font=("Segoe UI", 11, "bold"),
            fg="#374151",
            bg=parent["bg"]
        ).pack(side="left", padx=(0, 15))
        
        # Champ de saisie à droite
        entry = tk.Entry(
            frame,
            textvariable=var,
            font=("Segoe UI", 11),
            fg="#111827",
            bg="white",
            relief="solid",
            bd=1,
            insertbackground="#2563EB",
            width=30
        )
        entry.pack(side="left", fill="x", expand=True, ipady=8)
        
        frame.pack(fill="x", pady=8, anchor="w")
        return frame

    def _input_field(self, parent, label, var, index):
        """Crée un champ de saisie avec son label sur la même ligne"""
        return self._create_input_field(parent, label, var)

    def _checkbox_field(self, parent, text, var, cmd=None):
        """Crée une case à cocher"""
        frame = tk.Frame(parent, bg="white")
        frame.pack(fill="x", pady=8)
        
        cb = tk.Checkbutton(
            frame,
            text=text,
            variable=var,
            font=("Segoe UI", 12),
            fg="#111827",
            bg="white",
            activebackground="white",
            activeforeground="#111827",
            selectcolor="white",
            onvalue=True,
            offvalue=False,
            command=cmd,
            cursor="hand2"
        )
        cb.pack(anchor="w", padx=5)

    def _update_progress(self):
        """Met à jour la barre de progression"""
        for i, circle in enumerate(self.progress_circles, 1):
            if i < self.current_step:
                circle.config(bg="#10B981", fg="white", text="✓")
            elif i == self.current_step:
                circle.config(bg="#2563EB", fg="white", text=str(i))
            else:
                circle.config(bg="#E5E7EB", fg="#9CA3AF", text=str(i))

    def _update_view(self):
        """Affiche l'étape courante et cache les autres"""
        steps = [self.step1, self.step2, self.step3, self.step4, self.step5, self.step6]
        for i, step in enumerate(steps, 1):
            if i == self.current_step:
                step.pack(fill="both", expand=True)
            else:
                step.pack_forget()
        self._update_progress()

    def _go_step(self, n):
        """Navigue vers une étape spécifique"""
        self.current_step = n
        self._update_view()

    def _validate_step1(self):
        """ CORRIGÉ : Valide l'étape 1 et passe à l'étape 2"""
        self.current_step = 2
        
        #  CORRECTION : Affiche/masque le champ abonnement selon le type de client
        if self.type_client.get() == "abonne":
            self.abo_frame.pack(fill="x", pady=8)  # Affiche pour les abonnés
        else:
            self.abo_frame.pack_forget()  # Cache pour les visiteurs
            
        self._update_view()

    def _validate_step2(self):
        """ Valide l'étape 2"""
        if not self.var_nom.get().strip():
            messagebox.showwarning("Champ requis", "Le nom est obligatoire")
            return
            
        #  Vérifie le numéro d'abonnement seulement si client est abonné
        if self.type_client.get() == "abonne" and not self.var_num_abonnement.get().strip():
            messagebox.showwarning("Champ requis", "Le numéro d'abonnement est obligatoire pour les abonnés")
            return
            
        self.current_step = 3
        self._update_view()

    def _validate_step3(self):
        """Valide l'étape 3"""
        if not self.var_immat.get().strip():
            messagebox.showwarning("Champ requis", "L'immatriculation est obligatoire")
            return
            
        try:
            longueur = float(self.var_long.get())
            hauteur = float(self.var_haut.get())
            
            if longueur <= 0 or hauteur <= 0:
                messagebox.showwarning("Valeur invalide", "Les dimensions doivent être positives")
                return
                
        except ValueError:
            messagebox.showwarning("Format invalide", "Veuillez entrer des valeurs numériques valides pour les dimensions")
            return
            
        self.current_step = 4
        self._update_view()

    def _validate_step4(self):
        """Valide l'étape 4"""
        if self.var_livraison.get():
            if not self.var_livr_adr.get().strip():
                messagebox.showwarning("Champ requis", "L'adresse de livraison est obligatoire")
                return
            if not self.var_livr_hr.get().strip():
                messagebox.showwarning("Champ requis", "L'heure de livraison est obligatoire")
                return
                
        self.current_step = 5
        self._update_view()

    def _validate_step5(self):
        """Valide l'étape 5 et envoie les données"""
        try:
            # Appel au contrôleur
            resultat = self.gui.acces_controller.procedure_entree(
                nom=self.var_nom.get().strip(),
                adresse=self.var_adresse.get().strip(),
                immatriculation=self.var_immat.get().strip(),
                longueur=float(self.var_long.get()),
                hauteur=float(self.var_haut.get())
            )
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'enregistrement : {str(e)}")
            return

        # Affiche le ticket de confirmation
        self.result.config(state="normal")
        self.result.delete("1.0", "end")
        
        current_time = datetime.datetime.now().strftime('%d/%m/%Y %H:%M')
        
        # Gérer resultat qui peut être un string ou un dict
        if isinstance(resultat, dict):
            place_id = resultat.get('place_id', 'N/A')
            ticket_numero = resultat.get('ticket_numero', 'N/A')
        else:
            # Si c'est une chaîne, extraire l'info de place si possible
            place_id = 'N/A'
            ticket_numero = 'N/A'
            # Essayer de trouver un numéro de place dans la chaîne
            match = re.search(r'[Pp]lace\s*(\w+\d+)', str(resultat))
            if match:
                place_id = match.group(1)
        
        # : Afficher l'abonnement seulement si rempli
        abonnement_info = ""
        if self.var_num_abonnement.get().strip():
            abonnement_info = f"  • Abonnement: {self.var_num_abonnement.get():<20}\n"
        
        ticket_content = f"""

         TICKET DE STATIONNEMENT                                      

                                                                        
   CLIENT                                                               
  • Nom: {self.var_nom.get():<20}                                       
  • Type:{self.type_client.get().capitalize():<20}                      
  • Prénom: {self.var_prenom.get():<20}                                 
{abonnement_info}\
                                                                        
   VÉHICULE                                                             
  • Immat.: {self.var_immat.get():<20}                                  
  • Dimensions: {self.var_long.get()} × {self.var_haut.get()} m{' ':>10}
                                                                        
   ATTRIBUTION                                                          
  • Place n°: {place_id:<20}                     
  • Ticket n°: {ticket_numero:<20}               
  • Paiement: {self.var_paiement.get():<20}                             
                                                                        
   {current_time:^30}                                                   
                                                                        

"""
        
        self.result.insert("end", ticket_content)
        self.result.config(state="disabled")
        
        self.current_step = 6
        self._update_view()

    def _toggle_livr(self):
        """Affiche/masque les champs de livraison"""
        if self.var_livraison.get():
            self.livr_container.pack(fill="x", pady=(5, 10))
        else:
            self.livr_container.pack_forget()

    def _reset(self):
        """Réinitialise le formulaire"""
        # Réinitialiser toutes les variables
        self.var_nom.set("")
        self.var_prenom.set("")
        self.var_tel.set("")
        self.var_adresse.set("")
        self.var_num_abonnement.set("")
        self.var_immat.set("")
        self.var_long.set("")
        self.var_haut.set("")
        self.var_livraison.set(False)
        self.var_entretien.set(False)
        self.var_maintenance.set(False)
        self.var_pack.set(False)
        self.var_livr_adr.set("")
        self.var_livr_hr.set("")
        self.type_client.set("visiteur")
        self.var_paiement.set("CB")
        
        # Réinitialiser l'affichage
        self.abo_frame.pack_forget()  # Cache le champ abonnement
        self.livr_container.pack_forget()
        self.result.config(state="normal")
        self.result.delete("1.0", "end")
        self.result.config(state="disabled")
        
        # Retour à l'étape 1
        self.current_step = 1
        self._update_view()