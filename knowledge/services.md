# Services

NOVA affiche et pilote les services systemd depuis la page **Services**.
Le service principal s'appelle `nova.service`.

## Voir l'état d'un service

Ouvrez **Services**. Chaque carte indique l'état (`active`, `inactive`, `failed`) et le sous-état.
La page affiche aussi le PID principal et le temps actif.

## Redémarrer un service

1. Ouvrez **Services**.
2. Cherchez le service, par exemple `minecraft`.
3. Cliquez sur **Redémarrer**.

Le bouton demande la permission `services.manage` (opérateur ou administrateur).
Un journal d'audit enregistre l'action.

## Lire les journaux

Ouvrez la carte du service, puis l'onglet des journaux.
Vous pouvez filtrer les lignes et copier le texte.
Les secrets connus de NOVA sont masqués.

## Un service est en échec

Ouvrez la page **Services** et lisez les dernières lignes du journal.
Les causes fréquentes : port occupé, fichier de configuration invalide, droits incorrects, mémoire insuffisante.
Après la correction, cliquez sur **Redémarrer**.

## Service introuvable

Un service absent du tableau de bord n'est pas géré par NOVA.
Ajoutez son nom à `NOVA_MANAGED_UNITS` dans `/etc/nova/nova.env`, puis redémarrez `nova.service`.
