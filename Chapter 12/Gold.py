import requests
from bs4 import BeautifulSoup
import re
import arabic_reshaper
from bidi.algorithm import get_display

url = "https://www.tgju.org/profile/geram18"

# 1) دریافت HTML
response = requests.get(url)
html = response.text
soup = BeautifulSoup(html, "html.parser")

date = soup.find("span", class_="tgju-widget-up-i")
patternDate = r'-i\">((\d*)\s*(\D*)) <i'
Date = re.findall(patternDate, str(date))


###############
box = soup.find("div", class_="tgju-widget light has-icon")

patternTitle = r'!important;\">(\D*)</th>'
Titles = re.findall(patternTitle, str(box))


patternFeatures = r'<td class=\"text-right\">(\D+)</td>'
fetures = re.findall(patternFeatures, str(box))


patternToday = r'<td class=\"text-left\">(\S*)</'
Today = re.findall(patternToday, str(box))


patternUpDown= r'<td class=\"text-left\"><span>(\S*)</span></'
UpDown = re.findall(patternUpDown, str(box))

reshaped = arabic_reshaper.reshape(f"ًقیمت طلا {Date[0][0]} در یک نگاه")
bidi_text = get_display(reshaped)
print(bidi_text)

print(get_display(arabic_reshaper.reshape(Titles[1])),"\t\t",get_display(arabic_reshaper.reshape(Titles[0])))
print(get_display(arabic_reshaper.reshape(Today[0])),"\t",get_display(arabic_reshaper.reshape(fetures[0])))
print(get_display(arabic_reshaper.reshape(UpDown[0])),"\t",get_display(arabic_reshaper.reshape(fetures[1])))
print(get_display(arabic_reshaper.reshape(UpDown[1])),"\t",get_display(arabic_reshaper.reshape(fetures[2])))
print(get_display(arabic_reshaper.reshape(Today[4])),"\t",get_display(arabic_reshaper.reshape(fetures[4])))


with open("Gold.txt",'w', encoding="utf-8") as file:
    file.write("***"+arabic_reshaper.reshape(f"ًقیمت طلا {Date[0][0]} در یک نگاه")+"***\n")
    file.write(arabic_reshaper.reshape(Titles[1])+"\t\t\t"+arabic_reshaper.reshape(Titles[0])+"\n")
    file.write(arabic_reshaper.reshape(Today[0])+"\t"+arabic_reshaper.reshape(fetures[0])+"\n")
    file.write(arabic_reshaper.reshape(UpDown[0])+"\t"+arabic_reshaper.reshape(fetures[1])+"\n")
    file.write(arabic_reshaper.reshape(UpDown[1])+"\t"+arabic_reshaper.reshape(fetures[2])+"\n")
    file.write(arabic_reshaper.reshape(Today[4])+"\t"+arabic_reshaper.reshape(fetures[4])+"\n")

print("Done!")