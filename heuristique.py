import re
import requests
#import urllib.request

#lecture_site = urllib.request.urlopen("https://www.cybermalveillance.gouv.fr")
#contenu = lecture_site.read().decode('utf-8')

url = "https://www.cybermalveillance.gouv.fr"
reponse = requests.get(url)
contenu = reponse.text.lower()

print(contenu)

keywords = [
        "république française",
        "ministère",
        "gouvernement",
        "service public",
        "directeur de la publication",
        "hébergeur"
        ]


keywords_found = []

for word in keywords:
    if word in contenu:
        keywords_found.append(word)

    print("Mots trouvés :", keywords_found)

def organisme(lecture_site, contenu):

    #nom_organisme = input("Quel est le nom de domaine de l'organisme publique? \n")
    nom_organisme = lecture_site

    print(nom_organisme)

    if nom_organisme.endswith(".gouv.fr"):
        print("Le domaine est bien un nom de domaine d'organisme publique")

    if re.search(r"\b\d{14}\b"):
        print("Le domaine est bien un nom de domaine d'organisme publique")
        
    if keywords == True:
        print("Il y a des chances pour que ce domaine soit un nom de domaine publique.")

    else:
        print("Ne fait pas parti d'un domaine d'organisme publique")

    



