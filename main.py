from translation_api import translation
from fetch_chapter import fetch
from to_epub import update_livre

####################################################################

#Ne marche que pour xszj.org pour l'instant (non tester pour d'autre site)
url = "https://xszj.org/..." # Le lien du premier chapitre
titre="" #Titre du livre
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/117.0.0.0 Safari/537.36"
}
google_api="" # Ne pas publier sur le github
time_sleep=5 #nombre de seconde entre deux fetch pour éviter les bans du site

####################################################################

def main():
    mode=None
    nombre_chapitre="None"
    try:
        with open("tmp/dernier_chapitre.txt","r", encoding="utf-8") as f:
            while mode!="y" and mode!="n":
                mode=input("Utiliser le dernier chapitre? y/n : ")
            if mode=="y":
                print("Utilisation du dernier chapitre.") #Dernier chapitre mis en mémoire
                dernier_chapitre = f.read()
            else:
                print("Utilisation de l'url globale.") #Utilisation de la variable global url
                dernier_chapitre=url
    except:
        print("Fichier non trouvé, utilisation de l'url global")
        dernier_chapitre=url
    while not nombre_chapitre.isdigit():
        nombre_chapitre=input("Nombre de chapitre: ")
    nombre_chapitre=int(nombre_chapitre)
    chapter_list=fetch(dernier_chapitre, nombre_chapitre, headers, time_sleep)
    add_list=[]
    for page in chapter_list:
        chapter=translation(page[1],page[0],google_api)
        if chapter==-1: # Si il y a une erreur
            break
        titre_chapter, chapter = chapter.split('\n', 1)
        add_list.append((titre_chapter,chapter)) 
    update_livre(titre,add_list) 

main()