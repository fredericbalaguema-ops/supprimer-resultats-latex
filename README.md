Suppression des résultats dans un document LaTeX

Présentation

Ce projet est un script Python permettant de supprimer automatiquement les blocs de résultats d'un document LaTeX.

Il conserve les consignes et les autres contenus du document tout en supprimant les environnements "resultat".

Fonctionnalités

- Lecture automatique d'un fichier ".tex".
- Détection des blocs "\begin{resultat}" et "\end{resultat}".
- Suppression des blocs de résultats.
- Création d'un nouveau fichier sans modifier le fichier original.
- Comptage des blocs supprimés.
- Vérification de l'absence des balises recherchées après traitement.

Technologies utilisées

- Python 3
- Module "re" (expressions régulières)

Utilisation

1. Installer Python 3.
2. Placer le document LaTeX dans le même dossier que le script.
3. Configurer les variables "fichier_source" et "fichier_sortie" dans "supprimer_resultats.py".
4. Exécuter le programme :

python supprimer_resultats.py

Le fichier nettoyé sera généré à l'emplacement indiqué dans "fichier_sortie".

Auteur

Frédéric BALAGUEMA

GitHub : "fredericbalaguema-ops" (https://github.com/fredericbalaguema-ops)

Licence

Ce projet est distribué sous licence MIT.