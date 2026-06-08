# main file grab movie titles from url of film site
from cmath import isinf
from string import printable

import requests
from bs4 import BeautifulSoup


def fetch_url():
    # fetch the url and print the status code and content
    # res = requests.get("https://www.rex-filmbuehne.de/inhalt/nfb/liste")
    res = requests.get("https://www.woki.de/programm")
    print(res.status_code)
    # get the text content of the response
    text = res.text
    # convert the text content to a BeautifulSoup object
    soup = BeautifulSoup(text, "html.parser")
    print(soup.prettify())
    # img = soup.find("img")
    # for h2 in soup.find_all("h2"):
    #    print(h2)


def main():
    print("Hello from film-screenings-bonn!")
    fetch_url()


if __name__ == "__main__":
    main()
