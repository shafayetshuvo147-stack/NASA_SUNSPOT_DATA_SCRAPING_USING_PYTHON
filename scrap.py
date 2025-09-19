from bs4 import BeautifulSoup
import requests


url="http://fenyi.solarobs.epss.hu/DPD"

def find(file:str, y):
    html_content = requests.get(f"{url}/{y}/{file}").content
   # print(html_content.status_code)
    soup = BeautifulSoup(html_content, "html.parser")
    sitemap = soup.find("map", {"name": "sitemap"})
    href_with_title = [area.get("href") for area in sitemap.find_all("area") if area.has_attr("title")]
    print(href_with_title)
    file=file.replace("index.html",'')
    f = open(f"{file.strip('/')}.csv", "a")
    f.write('spot,Proj. U,Proj. WS,Corr. U.Corr. WS,B,L,LCM,Pos. angle,r\n')
    for i in href_with_title:
        data=requests.get(f"{url}/{y}/{file}/{i}").content
        soup = BeautifulSoup(data, "html.parser")
        tables = soup.find_all("table")
    
        table2 = tables[2]
        rows = table2.find_all("tr")
        for row in rows[2:]:
            tds = row.find_all("td")
            if not tds:
                continue
            row_data = [td.get_text(strip=True) for td in tds]
            f.write(",".join(row_data) + "\n") 

    f.close()
            
        

if(__name__=="__main__"):
#http://fenyi.solarobs.epss.hun-ren.hu/DPD/2001/index.html
#url="http://fenyi.solarobs.epss.hu/DPD"

    y = input("Enter year (e.g., 1971): ")
    html_content = requests.get(f"{url}/{y}/index.html").content
    soup = BeautifulSoup(html_content, "html.parser")
    
    links = []
    for table in soup.find_all("table", {"width": "990"}):
        for a in table.find_all("a", href=True):
            href = a['href']
            if href.endswith("index.html") and href[:4].isdigit():
                links.append(href)
    
    for link in links:
        find(y=y, file=link)
    