"""
Q1. Quelle l'utilite d'une variable ?
    [a] faire varier le temps d'execution d'un programme
    [b] stocker des donnees en memoire (jusqu'a fermeture du programme) #
    [c] sauvegarder des donnees lors d'une prochaine execution du programme

Q2. Le nom de variable "404web_error" est-il correct?
    [a] oui
    [b] non 

Q3. Que peut-on stocker dans une variable ?
    [a] un nombre #
    [b] du texte
    [c] une liste de joueurs
    [d] des donnees binaires (0 et 1)

Q4. Quelle fonction demande a l'utilisateur de saisir une information (ou clavier)?
    [a] input() 
    [b] get()
    [c] scanf() #
    [b] gestline()

Q5. la fonction "type()" sert a :
    [a] retourner la valeur d'une donne
    [b] retourner le type d'une donnee #
    [c] retourner la taille en memoire d'une donnee

Q6.  Quel est le bon usage de "format()" ?
    [a] format("prenom :", user_name)
    [b] "prenom : {}".format(user_name)
    [c] {.format("prenom : ", user_name)}
"""
"""
LES VARIABLE :
nommer une variable  : doit commencer par une lettre ou un underscore 
                       ne pas contenir de caractere speciaux 
                       ne pas contenir d'espaces
                       utiliser des underscores
"""
# un variable qui contient un entier
agePersonne = 14
# un variable qui contient un chaine de caractere
_agePersonne = "24"
prixHT= 120.46
# type qui retourne un type de donnee 
print(type(agePersonne))
print(type(_agePersonne))

# afficher la valeur d'un variable 
print(" l'age du personne:", agePersonne , "ans")

# format() : qui permet de formater du texte (chaine)

#texte = "l'age de la personne est {} ans et le prix HT est de {} $."
#print(texte.format(agePersonne, prixHT))
print( "l'age de la personne est de  {} ans et le prix HT est de {} $.".format(agePersonne, prixHT))