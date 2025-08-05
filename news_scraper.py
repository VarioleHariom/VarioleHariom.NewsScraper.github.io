import requests
from bs4 import BeautifulSoup

# Step 1: Target news website (example: BBC)
URL = "https://www.bbc.com/news"

# Step 2: Send request
response = requests.get(URL)

# Step 3: Parse HTML using BeautifulSoup
soup = BeautifulSoup(response.text, 'html.parser')

# Step 4: Find headline tags (usually h2 or h3, depending on website)
# Adjust the class or tag based on the actual website structure
headlines = soup.find_all(['h2', 'h3'])

# Step 5: Extract text and save to a .txt file
with open("headlines.txt", "w", encoding="utf-8") as file:
    for headline in headlines:
        title = headline.get_text(strip=True)
        if title:
            print(title)            # Print to console (optional)
            file.write(title + "\n")
