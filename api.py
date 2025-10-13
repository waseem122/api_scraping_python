import requests
import pandas as pd

res = requests.get('https://simple-books-api.click/books')
data = res.json()
df = pd.json_normalize(data)
print(df)