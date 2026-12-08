from bs4 import BeautifulSoup
html = """
<h1>Example Domain</h1>
<p><a href="https://www.iana.org/domains/example">More information...</a></p>
"""

soup = BeautifulSoup(html, "html.parser")

title = soup.find("h1").text.strip()
link = soup.find("a").get("href")

print("Title:", title)
print("Link:", link)