import re
import requests
#import urllib.request

#lecture_site = urllib.request.urlopen("https://www.cybermalveillance.gouv.fr")
#contenu = lecture_site.read().decode('utf-8')

url = "https://www.cybermalveillance.gouv.fr"
url_faux = "https://www.cybermalveillance.faux.fr"
reponse = requests.get(url)
contenu = reponse.text.lower()

#print(contenu)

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


if ".gouv.fr" in url:
    print("L'url se termine par .gouv.fr, le domaine appartient donc à un organisme publique.")

else:
    print("L'url ne se termine par .gouv.fr, le domaine n'appartient probabalement pas à un organisme publique.")


if re.search(r"\b\d{14}\b", contenu):
    print("Le contenu contient un numéro de siret, c'est bien un nom de domaine d'organisme publique")

else:
    print("Le contenu ne semble pas contenir de numéro de siret, le domaine n'appartient probablement pas à organisme publique")


def organisme(reponse, contenu):

    nom_organisme = reponse

    print("Test", nom_organisme)

    if nom_organisme.endswith(".gouv.fr"):
        print("Le domaine est bien un nom de domaine d'organisme publique")
        
    if keywords == True:
        print("Il y a des chances pour que ce domaine soit un nom de domaine publique.")

    else:
        print("Ne fait pas parti d'un domaine d'organisme publique")

    return nom_organisme
    



