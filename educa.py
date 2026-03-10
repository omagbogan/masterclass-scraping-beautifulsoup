import requests
from bs4 import BeautifulSoup
import time

with open('pages.txt', 'w') as f:
    for i in range(1, 10):  # 10 pages
        f.write(f'https://emploi.educarriere.ci/emploi/page/emploi/{i}\n')

with open('pages.txt', 'r') as inf:
    with open('emplois.csv', 'w', encoding='utf-8-sig') as outf:
        outf.write('titre,type,code,date_edition,date_limite,url\n')
        for row in inf:
            url = row.strip()
            response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
            if response.ok:
                soup = BeautifulSoup(response.text, 'lxml')
                blocs = soup.find_all('h4')
                for h4 in blocs:
                    a = h4.find('a')
                    if not a:
                        continue
                    titre = a.text.strip()
                    lien  = a['href']
                    parent = h4.find_parent()
                    items  = parent.find_all('li')
                    code = date_ed = date_lim = type_offre = ''
                    type_tag = parent.find('a', href=lambda h: h and 'offre' in h)
                    type_offre = type_tag.text.strip() if type_tag else ''
                    for li in items:
                        t = li.text.strip()
                        if 'Code'     in t: code     = t.split(':')[-1].strip()
                        if 'édition'  in t: date_ed  = t.split(':')[-1].strip()
                        if 'limite'   in t: date_lim = t.split(':')[-1].strip()
                    ligne = f'"{titre}","{type_offre}","{code}","{date_ed}","{date_lim}","{lien}"\n'
                    print(f'{titre} | {type_offre} | {date_lim}')
                    outf.write(ligne)
            time.sleep(2)