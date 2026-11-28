import re
#1. chemin du fichier source
fichier_source = "./document.tex"
#2. chemin du fichier de sortie
fichier_sortie = "./document_sans_resultats.tex"
#3. Lire le contenu du fichier source
with open(fichier_source, 'r', encoding='utf-8') as fichier:
    contenu = fichier.read()
#4. definir le motif a supprimer
motif = r'\\begin\{resultat\}.*?\\end\{resultat\}'
#5. Supprimer tous les blocs resultat
nouveau_contenu, nombre_supprime = re.subn(
    motif, '',
    contenu,
    flags=re.DOTALL
)
# Vérifier qu'aucune balise resultat ne subsiste
debut_restant = r"\begin{resultat}" in nouveau_contenu
fin_restante = r"\end{resultat}" in nouveau_contenu

print("Balise de début restante :", debut_restant)
print("Balise de fin restante :", fin_restante)

# Vérifier le nombre de suppressions
print("Nombre de blocs supprimés :", nombre_supprime)

if not debut_restant and not fin_restante:
    print("Vérification réussie !")
else:
    print("Attention : certaines balises subsistent.")
#6. Enregistrer le nouveau contenu 
with open(fichier_sortie, 'w', encoding='utf-8') as fichier:
    fichier.write(nouveau_contenu)
#7. Afficher le bilan
print('Traitement terminé !')
print(f'Nombre de blocs "resultats" supprimés : {nombre_supprime}')
print(f'Fichier genéré : {fichier_sortie}')
