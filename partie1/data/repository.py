"""
Module repository
=================

Gère la persistance des données (lecture/écriture dans des fichiers).
"""

import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

class Repository:
    """Classe utilitaire pour gérer la persistance des données."""

    @staticmethod
    def charger_clients():
        chemin = os.path.join(DATA_DIR, "clients.json")
        if not os.path.exists(chemin):
            return []
        with open(chemin, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def sauvegarder_clients(clients):
        chemin = os.path.join(DATA_DIR, "clients.json")
        with open(chemin, "w", encoding="utf-8") as f:
            json.dump(clients, f, indent=4, ensure_ascii=False)

    @staticmethod
    def charger_parking():
        chemin = os.path.join(DATA_DIR, "parking_config.json")
        if not os.path.exists(chemin):
            return []
        with open(chemin, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def sauvegarder_tickets(tickets):
        chemin = os.path.join(DATA_DIR, "tickets.json")
        with open(chemin, "w", encoding="utf-8") as f:
            json.dump(tickets, f, indent=4, ensure_ascii=False)
