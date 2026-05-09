import re
import requests
import socket
import whois
#import urllib.request

#lecture_site = urllib.request.urlopen("https://www.cybermalveillance.gouv.fr")
#contenu = lecture_site.read().decode('utf-8')

url = "https://www.cybermalveillance.gouv.fr"
url_2 = "https://www.info.gouv.fr"
url_3 = "https://www.interieur.gouv.fr"
url_4 = "https://stackoverflow.com"
url_faux = "https://www.cybermalveillance.faux.fr"

list_url = [url, url_2, url_3, url_4]

contenus = {}
for i in list_url:
    reponse = requests.get(i)
    contenus[i] = reponse.text.lower()


#reponse = requests.get(url)
#contenu = reponse.text.lower()

keywords = [
        "république française",
        "ministère",
        "gouvernement",
        "service public",
        "directeur de la publication",
        "hébergeur",
        "mentions légales",
        ]


keywords_found = []

for url, contenu in contenus.items():
    for word in keywords:
        if word in contenu:
            if word not in keywords_found:
                keywords_found.append(word)
        print("Mots trouvés :", keywords_found)

def terminologie(list_url):
    for i in list_url:
        if ".gouv.fr" in i:
            print("L'url se termine par .gouv.fr, le domaine appartient donc à un organisme publique.")

        else:
            print("L'url ne se termine par .gouv.fr, le domaine n'appartient probabalement pas à un organisme publique.")

terminologie(list_url)


def research_siret(contenus):
    for url, contenu in contenus.items():
        if re.search(r"\b\d{14}\b", contenu):
            print(f"Le contenu contient un numéro de siret pour {url}")

        else:
            print(f"Le contenu ne semble pas contenir de numéro de siret {url}")

research_siret(contenus)


ip = socket.gethostbyname("www.cybermalveillance.gouv.fr")
print("Adresse IP :", ip)

ip2 = socket.gethostbyname("www.info.gouv.fr")
print("Adresse IP :", ip2)

ip3 = socket.gethostbyname("www.interieur.gouv.fr")
print("Adresse IP :", ip3)


#infos_1 = whois.whois(url)
#print(infos_1)

#infos_2 = whois.whois(url_2)
#print(infos_2)

#infos_3 = whois.whois(url_3)
#print(infos_3)

#if siret in contenu:
#    print("siret trouvé")
#else:
#    print("siret non trouvé")
