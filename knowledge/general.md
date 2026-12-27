# Général

NOVA Server Manager est une interface web unique pour piloter un serveur Fedora.

## Se connecter

Ouvrez l'adresse du serveur dans le navigateur, par exemple `https://192.0.2.10:8443`.
Saisissez votre compte et votre mot de passe.
Après plusieurs échecs, la connexion est bloquée quelques minutes.

## Comptes et rôles

Trois rôles existent : `viewer`, `operator` et `admin`.
Un `viewer` consulte. Un `operator` agit sur les services, les fichiers et le terminal.
Un `admin` gère aussi les comptes et les réglages.

## Changer son mot de passe

Ouvrez le menu du compte en haut à droite, puis **Changer le mot de passe**.
Le mot de passe doit être long et unique.

## Sauvegardes

La page **Sauvegardes** crée et restaure des archives.
Une sauvegarde se lance à la demande ou automatiquement selon la configuration.
Restaurer une sauvegarde remplace les fichiers actuels : vérifiez la date avant de confirmer.

## Mettre à jour NOVA

Ouvrez **Mises à jour**.
La page affiche la version installée et la version disponible.
Lisez les notes avant de lancer la mise à jour.

## Mode Alpha

Le mode Alpha affiche les fonctions encore en fabrication, comme NOVA AI Studio.
Activez-le dans **Paramètres → Interface**.
Les fonctions Alpha peuvent encore avoir des bugs : ne les utilisez pas en production.

## Aide

Le bouton **Aide** en bas à gauche ouvre cette petite IA.
Elle répond à partir de ce guide et de GitHub Models.
Elle ne voit pas vos fichiers et ne peut pas agir sur le serveur.
