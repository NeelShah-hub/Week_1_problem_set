import requests
import string
from collections import Counter

url = "https://raw.githubusercontent.com/spyguessgame-boop/own_dataset/refs/heads/main/data.txt"

response = requests.get(url)
response.raise_for_status()

text_data = response.text[:1000]

clean_text = text_data.translate(
    str.maketrans('', '', string.punctuation)
)

tokens = clean_text.split()

print("Tokens:")
print(tokens)

print("\nTotal Tokens:", len(tokens))

counter = Counter(tokens)

print("\nMost Frequent Token: ",counter.most_common(1))
