# view/__init__.py
"""
Package des vues du projet DreamPark.

Ce module expose les vues disponibles :
 - ConsoleView : vue console générique
 - (futur) TkView : vue Tkinter/Graphique
 - (futur) WebView : interface web

Les vues ne contiennent aucune logique métier.
Elles affichent, demandent et formattent la présentation
en respectant strictement l’architecture MVC.
"""

from .view_console import ConsoleView


__all__ = [
    "ConsoleView",
]
