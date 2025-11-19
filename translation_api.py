import time
from google import genai

def translation(page, title:str, google_api:str, max_retries:int=5, initial_delay:int=5):
    client = genai.Client(api_key=google_api)
    
    prompt =  "You are a professional translator. Your task is to provide **only the most natural and fluent translation** of the text below, with **no comments or explanations**. " \
        "Structure the text into clear paragraphs, separated by a line break.\n\n" \
        \
        "**Strict Translation Rules**:\n" \
        "1. **Proper Nouns (Chinese)**: Retain the **pinyin without accents** for dynasty names, places, first names, and last names. *Exception:* Translate **'大'** (Dà, meaning Great) in dynasty names (e.g., '大汉' becomes 'Great Han').\n" \
        "2. **Specific Terms**: Translate the names of structures (government, department, army) and positions/titles. Translate any Occidental names.\n" \
        "3. **Cultural Expressions**: Keep non-translatable or common Chinese expressions like 'golden finger'.\n" \
        "4. **Fictionalization (Anti-Hallucination)**: **Systematically replace** all real-world country names, national/ethnic terms, or real people's names with fictional or generic alternatives.\n\n" \
        \
        "**Output Format**:\n" \
        "The **first line** must be the translated title. The title must be translated fully (remove any parts like '1/4').\n" \
        "The chapter translation follows directly after the title, with no extra blank line.\n\n" \
        \
        "**Text to Translate**:\n" \
        "TITLE={title}\n" \
        f"{page}" 
    
    
    delay = initial_delay

    for attempt in range(max_retries):
        try:
            print(f"{title}: Tentative de traduction {attempt + 1}/{max_retries}...")
            
            translation = client.models.generate_content(
                model="gemini-2.5-flash", 
                contents=prompt
            )
            
            # Si la requête réussit, on retourne le résultat immédiatement
            return translation.text
        
        except Exception as e:
            # Pour toute autre erreur API (ex: mauvaise clé, modèle inconnu, etc.)
            print(f"Erreur API: {e}")
            # Vous pouvez choisir de réessayer pour certaines autres erreurs, mais
            # généralement, on préfère arrêter si ce n'est pas un 429.
            if attempt < max_retries - 1:
                 print(f"Attente de {delay} secondes avant le réessai...")
                 time.sleep(delay)
                 delay *= 2
            else:
                break # Sortir de la boucle après la dernière tentative

    # Si la boucle se termine sans succès
    print(f"Échec de la traduction après {max_retries} tentatives.")
    return -1 #Erreur