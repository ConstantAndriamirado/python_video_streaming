# Python Video Streaming System (Client/Server)

Système de streaming vidéo développé en Python dans le cadre d’un projet de programmation réseau (Master 1).

Le projet simule un système de type “YouTube léger”, avec un serveur HTTP fournissant des vidéos et un client desktop capable de lire en streaming avec mise en cache locale.

## Présentation

Ce projet met en œuvre un système client-serveur permettant :

* de diffuser des vidéos depuis un serveur Python HTTP ;
* de les lire côté client en temps réel ;
* de maintenir la lecture même en cas de coupure du serveur grâce au cache local.

Le client fonctionne comme une application desktop avec interface graphique et lecteur vidéo intégré.

## Architecture

Le système est composé de deux parties :

### Serveur (Backend Python HTTP)

* Serveur HTTP Python
* Stockage des vidéos dans un dossier `server`
* Fournit les fichiers vidéo au client via requêtes HTTP

### Client Desktop

* Application desktop Windows
* Interface graphique avec CustomTkinter
* Lecture vidéo avec VLC Python bindings
* Consommation des vidéos via HTTP

## Fonctionnalités

### Serveur

* Hébergement de vidéos
* Réponse aux requêtes HTTP
* Fourniture de fichiers vidéo en streaming

### Client

* Liste des vidéos disponibles
* Sélection et lecture d’une vidéo
* Lecture via VLC intégré
* Interface graphique (CustomTkinter)
* Récupération des vidéos via API HTTP
* Mise en cache locale des données
* Lecture continue même en cas de coupure serveur (si cache disponible)

## Technologies utilisées

### Client

* Python
* CustomTkinter
* VLC Python bindings
* Requests
* BeautifulSoup
* PIL (Pillow)
* Threading

### Serveur

* Python HTTP server
* Gestion de fichiers
* API REST simple

## Fonctionnement

1. Le serveur expose les vidéos via HTTP
2. Le client récupère la liste des vidéos disponibles
3. L’utilisateur sélectionne une vidéo
4. La vidéo est streamée et stockée en cache local
5. VLC assure la lecture en continu
6. Si le serveur est interrompu, la lecture continue grâce au cache

## Objectifs pédagogiques

* Comprendre la programmation réseau en Python
* Implémenter une architecture client/serveur
* Manipuler HTTP et transfert de fichiers
* Gérer le streaming vidéo
* Optimiser la lecture via cache local
* Développer une interface desktop

## Améliorations possibles

* Ajout de streaming adaptatif (bitrate)
* Authentification utilisateur
* API REST complète
* Interface web en complément
* Gestion multi-utilisateurs
* Système de playlists
* Compression vidéo côté serveur

## Contexte académique

Projet réalisé en Master 1 Informatique dans le cadre du module de programmation réseau, visant à simuler un système de streaming vidéo distribué.

## Auteur

Constant Andriamirado

GitHub : https://github.com/ConstantAndriamirado
