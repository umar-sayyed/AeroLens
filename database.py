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
                port=os.environ.get("DB_PORT"),
                sslmode=os.environ.get("DB_SSLMODE", "prefer")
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

    def fetch_source(self):

        city=['Select One']
        self.curr.execute("SELECT DISTINCT source FROM flights ORDER BY source")
        cities=self.curr.fetchall()

        for i in cities:
            city.append(i[0])

        return(city)
    
    def fetch_destination(self,source):

        city=['Select One']
        self.curr.execute("SELECT DISTINCT destination FROM flights where source=%s ORDER BY destination",(source,))
        cities=self.curr.fetchall()

        for i in cities:
            city.append(i[0])

        return(city)


    def fetch_flights(self,source,destination):
        self.curr.execute("select airline,route,dep_time,duration,price from flights where source =%s and destination =%s",(source,destination,))

        flights=self.curr.fetchall()
        return flights
    


    def busy_airport(self):
        self.curr.execute("select source ,count(*) from(select source from flights union all select destination from flights) t  group by t.source order by count(*) desc")

        busy=self.curr.fetchall()

        airport=[]
        frequency=[]


        for i in busy:
            airport.append(i[0])
            frequency.append(i[1])

        return airport,frequency


    def airline_frequency(self):
        self.curr.execute("select airline,count(*) from flights group by airline order by count(*) desc")

        t=self.curr.fetchall()

        airline=[]
        frequency=[]

        for i in t:
            airline.append(i[0])
            frequency.append(i[1])


        return airline,frequency


    def daily_flights(self):

        self.curr.execute("select doj,count(*) from flights group by doj order by doj")
        daily=self.curr.fetchall()

        date=[]
        frequency=[]

        for i in daily:
            date.append(i[0])
            frequency.append(i[1])

        return date,frequency

        

