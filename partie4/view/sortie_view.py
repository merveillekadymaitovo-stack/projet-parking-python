import tkinter as tk
from tkinter import ttk, messagebox


class SortieView(tk.Frame):
    """
    Vue de sortie véhicule - Version corrigée et fonctionnelle
    """

    def __init__(self, root, gui):
        super().__init__(root, bg="#F8F9FA")
        self.gui = gui
        self._build_widgets()

    def _build_widgets(self):
        # ============================
        # HEADER
        # ============================
        header = tk.Frame(self, bg="white", height=100)
        header.pack(fill="x", side="top")

        tk.Label(
            header,
            text="Sortie de Véhicule",
            font=("Segoe UI", 20, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w", padx=40, pady=(25, 5))

        tk.Label(
            header,
            text="Récupérez votre véhicule via le téléporteur",
            font=("Segoe UI", 11),
            fg="#6B7280",
            bg="white"
        ).pack(anchor="w", padx=40, pady=(0, 20))

        tk.Frame(header, bg="#E5E7EB", height=2).pack(fill="x")

        # ============================
        # CONTENU PRINCIPAL
        # ============================
        main_container = tk.Frame(self, bg="#F8F9FA")
        main_container.pack(fill="both", expand=True, padx=40, pady=30)

        card = tk.Frame(main_container, bg="white", relief="solid", bd=1)
        card.pack(fill="both", expand=True)

        card_content = tk.Frame(card, bg="white")
        card_content.pack(fill="both", expand=True, padx=50, pady=40)

        tk.Label(
            card_content,
            text="Rechercher un Véhicule",
            font=("Segoe UI", 18, "bold"),
            fg="#111827",
            bg="white"
        ).pack(anchor="w")

        tk.Label(
            card_content,
            text="Utilisez votre ticket ou immatriculation",
            font=("Segoe UI", 12),
            fg="#6B7280",
            bg="white"
        ).pack(anchor="w", pady=(0, 25))

        # ============================
        # TYPE DE RECHERCHE
        # ============================
        self.search_type = tk.StringVar(value="ticket")

        options_frame = tk.Frame(card_content, bg="white")
        options_frame.pack(fill="x", pady=(0, 20))

        tk.Radiobutton(
            options_frame,
            text="Numéro de Ticket",
            value="ticket",
            variable=self.search_type,
            command=self._update_search_field
        ).pack(side="left", padx=10)

        tk.Radiobutton(
            options_frame,
            text="Immatriculation",
            value="immatriculation",
            variable=self.search_type,
            command=self._update_search_field
        ).pack(side="left", padx=10)

        # ============================
        # CHAMPS DE SAISIE
        # ============================
        self.entry_frame = tk.Frame(card_content, bg="white")
        self.entry_frame.pack(fill="x")

        self.entry_ticket = tk.Entry(self.entry_frame, font=("Segoe UI", 12))
        self.entry_ticket.insert(0, "Ex: TK1234567890")
        self.entry_ticket.pack(fill="x", ipady=10)

        self.entry_immat = tk.Entry(self.entry_frame, font=("Segoe UI", 12))
        self.entry_immat.insert(0, "Ex: AB-123-CD")

        # ============================
        # CONFIRMATION + BOUTON
        # ============================
        self.var_confirm = tk.BooleanVar()

        tk.Checkbutton(
            card_content,
            text="Confirmer la recherche",
            variable=self.var_confirm,
            command=self._toggle_search_button
        ).pack(anchor="w", pady=(20, 10))

        self.search_btn = tk.Button(
            card_content,
            text=" Rechercher",
            bg="#9CA3AF",
            fg="white",
            state="disabled",
            command=self._on_search
        )
        self.search_btn.pack(anchor="e")

        # ============================
        # RÉSULTATS
        # ============================
        self.result_text = tk.Text(
            main_container,
            height=15,
            font=("Consolas", 10),
            bg="#F9FAFB",
            wrap="word"
        )
        self.result_text.pack(fill="both", expand=True, pady=20)
        self.result_text.config(state="disabled")

    # ============================
    # LOGIQUE
    # ============================
    def _update_search_field(self):
        self.entry_ticket.pack_forget()
        self.entry_immat.pack_forget()

        if self.search_type.get() == "ticket":
            self.entry_ticket.pack(fill="x", ipady=10)
        else:
            self.entry_immat.pack(fill="x", ipady=10)

        self.var_confirm.set(False)
        self.search_btn.config(state="disabled", bg="#9CA3AF")

    def _toggle_search_button(self):
        if self.var_confirm.get():
            self.search_btn.config(state="normal", bg="#2563EB")
        else:
            self.search_btn.config(state="disabled", bg="#9CA3AF")

    def _on_search(self):
        if self.search_type.get() == "ticket":
            value = self.entry_ticket.get().strip()
        else:
            value = self.entry_immat.get().strip()

        if not value or value.startswith("Ex:"):
            messagebox.showwarning("Erreur", "Veuillez saisir une valeur valide.")
            return

        try:
            if self.search_type.get() == "ticket":
                result = self.gui.sortie_controller.procedure_sortie_by_ticket(value)
            else:
                result = self.gui.sortie_controller.procedure_sortie(value)

            self._display_result(result)

        except Exception as e:
            self._display_error(str(e))

    def _display_result(self, result):
        self.result_text.config(state="normal")
        self.result_text.delete("1.0", "end")

        #  CORRECTION MAJEURE ICI
        if isinstance(result, dict) and result:
            self.result_text.insert("end", " VÉHICULE TROUVÉ\n")
            self.result_text.insert("end", "=" * 50 + "\n\n")
            self.result_text.insert("end", f"Immatriculation : {result.get('immatriculation', 'N/A')}\n")
            self.result_text.insert("end", f"Ticket n°       : {result.get('ticket_numero', 'N/A')}\n")
            self.result_text.insert("end", f"Place           : {result.get('place_id', 'N/A')}\n")
        else:
            self.result_text.insert("end", " VÉHICULE NON TROUVÉ\n")
            self.result_text.insert("end", "=" * 50 + "\n")
            self.result_text.insert("end", "Aucun véhicule correspondant.\n")

        self.result_text.config(state="disabled")
        self.var_confirm.set(False)

    def _display_error(self, msg):
        self.result_text.config(state="normal")
        self.result_text.delete("1.0", "end")
        self.result_text.insert("end", " ERREUR\n")
        self.result_text.insert("end", msg)
        self.result_text.config(state="disabled")
