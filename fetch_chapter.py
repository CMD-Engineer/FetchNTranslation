import requests,time
from bs4 import BeautifulSoup

def fetch(url: str, nombre: int, headers, time_sleep: int)->list[tuple]:
    j=0
    chapitre=True
    page=[]
    chapter_list=[]
    for i in range(nombre):
        print(str(i) + " " + url)
        response = requests.get(url, headers=headers)

        response.encoding = response.apparent_encoding
        soup = BeautifulSoup(response.text, "html.parser")


        # le chapitre suivant
        chapitre_suivant = soup.find('a', string="下一页")
        if not chapitre_suivant:
            chapitre_suivant = soup.find('a', string="下一章")
        if not chapitre_suivant:
            with open("tmp/dernier_chapitre.txt", "w", encoding="utf-8") as f:
                f.write(f"{url}")
            return chapter_list
        
        if "page" not in url or j==0:
            j+=1
            title_tag = soup.find("h1", class_="bookname")
            new_title = title_tag.get_text(strip=True) if title_tag else "Titre non trouvé"

            chapitre=True

        lien = chapitre_suivant.get('href')

        # Extraire le chapitre
        book_div = soup.find("div", id="booktxt")
        paragraphs_text = "\n".join(p.get_text(strip=True) for p in book_div.find_all("p"))

        if (chapitre==True and j!=1) or ((i+1)==nombre):
            if (i+1)==nombre: 
                j+=1
                with open("tmp/dernier_chapitre.txt", "w", encoding="utf-8") as f:
                    f.write(f"{url}")
            page="\n".join(page)
            chapter_list.append((title,page))
            
            page=[paragraphs_text]
        else:
            page.append(paragraphs_text)
 

        url = f"https://xszj.org{lien}"
        
        title=new_title
        chapitre=False
        time.sleep(time_sleep) # Pour éviter de ce faire ban pour trop de requête
    return chapter_list