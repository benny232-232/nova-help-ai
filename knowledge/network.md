# Réseau

La page **Réseau** regroupe les interfaces, les ports en écoute, le pare-feu et Tailscale.

## Connaître l'adresse IP du serveur

Ouvrez **Réseau**. La première section liste les interfaces et leurs adresses IPv4 et IPv6.
L'adresse de l'interface principale est celle à utiliser sur le réseau local.

## Vérifier les ports en écoute

La page **Réseau** affiche les ports en écoute, le programme associé et l'adresse d'écoute.
Une adresse `0.0.0.0` écoute sur toutes les interfaces ; `127.0.0.1` reste locale.

## Ouvrir un port dans le pare-feu

1. Ouvrez **Réseau**.
2. Dans la section pare-feu, ajoutez le port et le protocole.
3. Vérifiez que le port apparaît dans la liste.

Cette action demande la permission `network.tools`.
Sur Fedora, le pare-feu est géré par `firewalld`.

## Accès à distance avec Tailscale

Tailscale donne une adresse privée stable au serveur.
Installez Tailscale, connectez le serveur au même réseau que vos appareils, puis utilisez l'adresse Tailscale dans le navigateur.

## HTTPS et certificat

NOVA sert l'interface en HTTPS quand `NOVA_SSL_CERTFILE` et `NOVA_SSL_KEYFILE` sont définis.
Un certificat invalide provoque un avertissement du navigateur. Vérifiez les dates et le nom du certificat.

## Tester une connexion

La page **Réseau** propose des diagnostics en lecture seule : adresse, route, DNS, sockets.
Utilisez-les avant de modifier le pare-feu.
