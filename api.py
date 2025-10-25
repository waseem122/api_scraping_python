import requests
import pandas as pd
from sqlalchemy import create_engine

res = requests.get('https://simple-books-api.click/books')
data = res.json()
df = pd.json_normalize(data)
mysql_str = 'mysql+pymysql://root:root@localhost:3306/apidata'
db_conn = create_engine(mysql_str)
print(df)
df.to_sql(name='books2', con=db_conn, if_exists='replace', index=False)