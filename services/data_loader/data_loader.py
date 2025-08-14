import mysql.connector
from fastapi import FastAPI
import uvicorn
from password import Password

app = FastAPI()

@app.get('/')
async def root():
    conn = mysql.connector.connect(
      host="localhost",
      user="root",
      password=Password,
      database=""
    )
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM data")
    result = cursor.fetchall()
    data = dict()
    for row in result:
        data[row[0]] = {'id': row[0],
                'first_name': row[1],
                'last_name': row[2]}
    conn.close()
    return data

if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=8000)