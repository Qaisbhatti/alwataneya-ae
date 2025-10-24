from playwright.sync_api import sync_playwright
import json
import time 
from bs4 import BeautifulSoup

def fetch_data(urls):

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        for url in urls:
            url = "https://www.copart.com/lot/74041464/clean-title-2022-dodge-charger-sxt-ny-syracuse"
            page.goto(url)
            time.sleep(5)
            html = page.content()
            time.sleep(5)

            soup = BeautifulSoup(html, 'html.parser')

            # with open("sample_play.html", 'w', encoding='utf-8') as f:
            #     f.write(html)
            try:
                title = soup.find("span",{"id":"title"}).text.strip()
            except:
                title = ""

            try:
                bid_id = "#" + soup.find("span",{"id":"bidid"}).text.replace("#","").strip()
            except:
                bid_id = ""

            try:
                price = soup.find("span",{"id":"price"}).text.strip()
            except:
                price = ""

            model_year = ""
            try:
                model_years = soup.find("div",{"class":"highlights row text-center"}).find_all("div",{"class":"item col-md-3 col-6"})
                for model in model_years:
                    if "year." in model.find("img")['src']:
                        model_year = model.text.strip()
            except:
                pass

            fuel_type = ""
            try:
                fuel_types = soup.find("div",{"class":"highlights row text-center"}).find_all("div",{"class":"item col-md-3 col-6"})
                for fuel in fuel_types:
                    if "FuelType" in fuel.find('img')['src']:
                        fuel_type = fuel.text.strip()
            except:
                pass

            automatic = ""
            try:
                find_automatic = soup.find("div",{"class":"highlights row text-center"}).find_all("div",{"class":"item col-md-3 col-6"})
                for auto in find_automatic:
                    if "transmission" in auto.find('img')['src']:
                        automatic = auto.text.strip()
            except:
                pass

            color = ""
            try:
                find_color = soup.find("div",{"class":"highlights row text-center"}).find_all("div",{"class":"item col-md-3 col-6"})
                for colors in find_color:
                    if "Color" in colors.find('img')['src']:
                        color = colors.text.strip()
            except:
                pass
            
            doors = ""
            try:
                find_doors = soup.find("div",{"class":"highlights row text-center"}).find_all("div",{"class":"item col-md-3 col-6"})
                for door in find_doors:
                    if "Doors" in door.find('img')['src']:
                        doors = door.text.strip()
            except:
                pass

            try:
                location = soup.find("div",{"class":"highlights row text-center"}).find("li",{"class":"item col-md-3 col-6"}).text.strip()
            except:
                location = ""

            images_urls_list = []
            try:
                find_images = soup.find("ul",{'class':"list-unstyled row"}).find_all("li")
                for img in find_images:
                    images_urls_list.append(img.find("a").find('img')['src'])
            except:
                pass

            features_dict = {}
            try:
                find_features = soup.find("div",{"id":"features"}).find('tbody').find_all("tr")
                for feature in find_features:
                    key_name = feature.find('th').text.strip()
                    value_name = feature.find("td").text.strip()
                    features_dict.update({key_name:value_name})
            except:
                pass

            try:
                vehicle_notes = soup.find("p",{"id":"vehicle-notes"}).text.strip()
            except:
                vehicle_notes = ""

            try:
                descriptions = soup.find("p",{"id":"descriptions"}).text.strip()
            except:
                descriptions = ""

            try:
                condition_analysis = soup.find("div",{"class":"condition_analysis"}).find("div").text.strip()
            except:
                condition_analysis = ""

            data_payload = {
                "title":title,
                "bid_id":bid_id,
                "price":price,
                "model_year":model_year,
                "fuel_type":fuel_type,
                "automatic":automatic,
                "color":color,
                "doors":doors,
                "location":location,
                "images":images_urls_list,
                "vehicle_notes":vehicle_notes,
                "description":descriptions,
                "condition_analysis":condition_analysis
            }
            data_payload.update(features_dict)
            all_data.append(data_payload)
            with open("alwataneya.ae.json", 'w', encoding='utf-8') as j:
                json.dump(all_data, j, indent=4)
        

    
if __name__ == "__main__":
    all_data = []
    urls = [
        "https://alwataneya.ae/cars/Toyota-Camry-2017/66425/",
        "https://alwataneya.ae/cars/Toyota-Camry-2017/66404/",
        "https://alwataneya.ae/cars/Toyota-Camry-2010/66266/",
        "https://alwataneya.ae/cars/Toyota-Camry-2017/66262/",
        "https://alwataneya.ae/cars/Toyota-Camry-2017/66536/"
    ]
    fetch_data(urls)