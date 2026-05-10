import re
import requests
import socket
import whois
#import urllib.request

#lecture_site = urllib.request.urlopen("https://www.cybermalveillance.gouv.fr")
#contenu = lecture_site.read().decode('utf-8')

lien_utilisateur = input("Entrez un lien à tester : ")


url = "https://www.cybermalveillance.gouv.fr"
url_2 = "https://www.info.gouv.fr"
url_3 = "https://www.interieur.gouv.fr"
url_4 = "https://stackoverflow.com"
url_5 = "https://service-public.gouv.fr"
url_faux = "https://www.cybermalveillance.faux.fr"

list_url = [url, url_2, url_3, url_4, url_5, lien_utilisateur]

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

def look_for_keyword(keywords, keywords_found):
    for url, contenu in contenus.items():
        for word in keywords:
            if word in contenu:
                if word not in keywords_found:
                    keywords_found.append(word)
            print("Mots trouvés :", keywords_found)

look_for_keyword(keywords, keywords_found)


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


def look_for_ip(list_url):
    ip = socket.gethostbyname("www.cybermalveillance.gouv.fr")
    print(f"Adresse IP de {url} :", ip)

    ip2 = socket.gethostbyname("www.info.gouv.fr")
    print(f"Adresse IP de {url_2} :", ip2)

    ip3 = socket.gethostbyname("www.interieur.gouv.fr")
    print(f"Adresse IP de {url_3} :", ip3)

    ip4 = socket.gethostbyname("www.stackoverflow.com")
    print(f"Adresse IP de {url_4} :", ip4)

    ip5 = socket.gethostbyname("www.service-public.gouv.fr")
    print(f"Adresse IP de {url_5} :", ip5)

look_for_ip(list_url)


def find_logo(contenus):
    for url, contenu in contenus.items():
        if re.search(r"fr-logo", contenu):
            print(f"Marianne et devise trouvées sur {url}")
        else:
            print(f"La Marianne et la devise n'ont pas été trouvées sur {url}")

find_logo(contenus)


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
