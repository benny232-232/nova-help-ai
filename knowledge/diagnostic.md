# Diagnostic

La page **Diagnostic** rassemble l'état du serveur dans un seul rapport.
Elle donne une note de santé de 0 à 100 et des recommandations.

## Lire le rapport

1. Ouvrez **Diagnostic**.
2. Lisez la note et le niveau : bon, attention ou critique.
3. Suivez les recommandations, de la plus urgente à la moins urgente.

Le rapport couvre : système, services, réseau, mise à jour et métriques.

## Copier ou télécharger le rapport

Les boutons **Copier le rapport** et **Télécharger** produisent un texte Markdown.
Vous pouvez le coller dans une demande d'aide.

## Note basse ou critique

Vérifiez d'abord les services en échec, puis la mémoire et le disque.
Une mémoire au-dessus de 90 % ou un disque presque plein fait baisser la note.
Corrigez la cause, puis ouvrez de nouveau la page pour recalculer.

## Le serveur est lent

Ouvrez **Surveillance** pour voir la charge et la mémoire en temps réel.
Vérifiez les processus les plus consommateurs.
Ouvrez **Diagnostic** pour obtenir les recommandations.

## Une page affiche une erreur

L'erreur reste limitée à la page. Le menu et les autres pages continuent de fonctionner.
Cliquez sur **Réessayer**. Si l'erreur revient, cliquez sur **Recharger NOVA**.
