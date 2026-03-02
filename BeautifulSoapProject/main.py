import requests

def Sourcefile(path, url):
    r = requests.get(url)
    with open(path, "w", encoding="utf-8") as f:  # encoding add کرنا بہتر ہے
        f.write(r.text)

url = "https://www.dawn.com/latest-news"
Sourcefile("Savedfile/dawn.html", url)
