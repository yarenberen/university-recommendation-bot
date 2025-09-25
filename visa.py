import requests
from bs4 import BeautifulSoup as bs
import time

def randevuKontrolEt():
    URL = 'https://it-tr-appointment.idata.com.tr/tr/appointment-form'
    response = requests.get(URL)
    soup = bs(response.text, 'html.parser')

    durum_div = soup.find(id='availableDayInfo')
    durum_yazi = durum_div.get_text(strip=True) if durum_div else "Bilinmiyor"
    durum_yazi = durum_yazi.lower()

  
    if "randevu" in durum_yazi and "uygun" in durum_yazi:
        return True
    else:
        return False


while True:
    if randevuKontrolEt():
        print("Vize randevusu uygun ")
    else:
        print("Randevu yok ")
    time.sleep(60*5)