import psycopg2 as pg
from dotenv import load_dotenv
import os

load_dotenv()


class DB:
    def __init__(self):
        
        try:
            self.conn=pg.connect(
                database=os.environ.get("DB_DATABASE"),
                user=os.environ.get("DB_USER"),
                password=os.environ.get("DB_PASSWORD"),
                host=os.environ.get("DB_HOST"),
                port=os.environ.get("DB_PORT")
            )
            self.curr=self.conn.cursor()
            print("\nDatabase Connection Succesfull\n")

        except(Exception,pg.DatabaseError) as error:
            print("Database connection failed:", error)
            raise

        
    def close(self):
        if self.curr and not self.curr.closed:
            self.curr.close()

        if self.conn and not self.conn.closed:
            self.conn.close()

        print("Database connection closed successfully")

    def fetch_city(self):

        city=['Select One']
        self.curr.execute("select distinct(source)  from flights union select distinct(destination)  from flights ")
        cities=self.curr.fetchall()

        for i in cities:
            city.append(i[0])

        return(city)