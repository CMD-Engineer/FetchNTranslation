from ebooklib import epub, ITEM_DOCUMENT

TITRE_LIVRE = "My people have begun cultivating their Golden Core abilities, and the outside world is stunned!"

def creer_livre(titre):
    """Créer un nouveau livre EPUB vide."""
    book = epub.EpubBook()
    book.set_identifier("id001")
    book.set_title(titre)
    book.spine = ["nav"]
    book.toc = []
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    return book

def ajouter_chapitre(book, numero, titre, contenu):
    """Ajouter un chapitre au livre."""
    c = epub.EpubHtml(
        title=titre,
        file_name=f"chap_{numero:02d}.xhtml",
    )
    c.content = f"<h1>{titre}</h1>\n<p>{contenu.replace(chr(10), '</p><p>')}</p>"
    book.add_item(c)
    book.spine.append(c)
    book.toc.append(epub.Link(c.file_name, titre, f"chap{numero}"))
    #print(f"Chapitre ajouté : {titre}")

def sauvegarder_livre(book,titre):
    """Sauvegarder le livre EPUB."""
    epub.write_epub(f"{titre}.epub", book, {})
    print(f"Livre sauvegardé : {titre}.epub")

def update_livre(titre_livre: str, nouveaux_chapitres: list[tuple]):
    nom_fichier_epub = f"{titre_livre}.epub"
    chapitres_existants = []
    
    # LECTURE ANCIEN LIVRE
    try:
        ancien_book = epub.read_epub(nom_fichier_epub)
        print(f"Livre existant trouvé : {nom_fichier_epub}. Récupération des chapitres...")
        
        # Récupération des anciens chapitres (Le code d'extraction reste le même)
        for item in ancien_book.get_items_of_type(ITEM_DOCUMENT):
            if "nav" not in item.file_name and "toc.ncx" not in item.file_name:
                html_content = item.get_content().decode("utf-8")
                
                start_h1 = html_content.find('<h1>') + 4
                end_h1 = html_content.find('</h1>', start_h1)
                titre_chap = html_content[start_h1:end_h1] if start_h1 != 3 and end_h1 != -1 else item.file_name
                
                start_p = html_content.find('<p>') + 3
                end_p = html_content.rfind('</p>')
                contenu_chap_brut = html_content[start_p:end_p] if start_p != 2 and end_p != -1 else ""
                
                contenu_chap = contenu_chap_brut.replace('</p><p>', chr(10))
                
                if titre_chap and contenu_chap:
                    chapitres_existants.append((titre_chap, contenu_chap))

        # Création du nouveau livre basé sur le titre de l'ancien
        book = creer_livre(titre_livre)
        numero_chapitre = len(chapitres_existants) + 1 # Reprendre la numérotation après les anciens chaps
        
    #SI LA LECTURE ÉCHOUE
    except FileNotFoundError:
        print(f"Livre non trouvé : {nom_fichier_epub}. Création d'un nouveau livre...")
        book = creer_livre(titre_livre)
        numero_chapitre = 1

    except Exception as e:
        # Gérer d'autres erreurs de lecture (e.g., corruption)
        print(f"Erreur lors de la lecture du livre existant. Création d'un nouveau livre. Erreur: {e}")
        book = creer_livre(titre_livre)
        numero_chapitre = 1
        chapitres_existants = [] # On ignore les anciens chapitres si le livre est illisible


    # CONSTRUIRE LE LIVRE (AJOUTER ANCIENS ET NOUVEAUX CHAPITRES)
    tous_les_chapitres = chapitres_existants + nouveaux_chapitres
    
    # Si le livre a été créé au lieu d'être lu, la numérotation commence à 1
    # S'il a été lu, elle reprend à la suite.
    numero_chapitre = 1
    for titre, contenu in tous_les_chapitres:
        ajouter_chapitre(book, numero_chapitre, titre, contenu)
        numero_chapitre += 1
        
    # 4. SAUVEGARDER LE NOUVEAU LIVRE
    sauvegarder_livre(book, titre_livre)
    print("Mise à jour du livre terminée.")