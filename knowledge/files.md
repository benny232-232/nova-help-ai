# Fichiers

La page **Fichiers** parcourt plusieurs dossiers autorisés (les « racines »).
Elle ne sort jamais de ces racines.

## Ouvrir un dossier

1. Ouvrez **Fichiers**.
2. Choisissez une racine dans la liste.
3. Naviguez avec les dossiers.

La recherche filtre les noms dans le dossier courant.

## Modifier un fichier

Ouvrez le fichier puis l'éditeur.
La sauvegarde demande la permission `files.manage` (opérateur ou administrateur).
Les fichiers trop volumineux sont refusés : la limite est `NOVA_FILE_TEXT_MAX_MB`.

## Téléverser un fichier

Cliquez sur **Téléverser**, puis choisissez le fichier.
La taille maximale est `NOVA_FILE_UPLOAD_MAX_MB` (5 Mo par défaut).

## Télécharger un fichier

Ouvrez le menu du fichier et cliquez sur **Télécharger**.
Le nom d'origine est conservé.

## Ajouter une racine

Les racines sont définies par `NOVA_FILE_ROOTS_RAW` dans `/etc/nova/nova.env`.
Séparez les chemins par une virgule, puis redémarrez `nova.service`.
N'ajoutez jamais le dossier du bot Discord ni `/etc`.

## Erreur de permission

Ouvrez les droits du dossier avec la page **Terminal** si vous y avez accès.
Le service `nova` doit pouvoir lire et écrire le dossier.
Corrigez le propriétaire ou le groupe, puis réessayez.
