# Spécification fonctionnelle — Projet DreamPark

## 1. Contexte
DreamPark est un système de gestion de parking intelligent.  
Il permet de gérer automatiquement les places, les abonnements, les services (livraison, entretien, maintenance) et de produire des statistiques de fréquentation.

## 2. Acteurs
- **Client** : utilise le parking, peut être abonné ou non.
- **Super Abonné** : client bénéficiant du pack garanti.
- **Voiturier** : effectue les livraisons.
- **Administrateur** : consulte et édite les statistiques.
- **Accès** : point d’entrée/sortie avec caméra, borne, téléporteurs, panneau.
- **Parking (système)** : gère les places, les abonnements et les services.

## 3. Cas d’utilisation
- **Se garer** : attribution d’une place, téléportation, ticket.
- **Reprendre la voiture** : restitution via téléporteur, libération de la place.
- **S’abonner / se désabonner** : gestion des abonnements.
- **Demander un service** : livraison, entretien, maintenance.
- **Consulter les statistiques** : fréquentation, services, abonnements.

## 4. Contraintes métier
- Une place est compatible si la voiture respecte ses dimensions.
- L’identifiant d’une place est unique (niveau + numéro).
- Le nombre de places disponibles est mis à jour en temps réel.
- Le pack garanti assure une place même en cas de saturation.
- Les abonnés ont accès à des services supplémentaires.
- Le système garde une trace de chaque passage et service.

## 5. Architecture
- **Modèle (Model)** : classes métier (Client, Voiture, Place, Parking, Abonnement, Service, Contrat, Placement, Statistique).
- **Contrôleur (Controller)** : coordination des opérations (Accès, Borne, Panneau, Téléporteur).
- **Vue (View)** : interface graphique (non implémentée en Partie 0).