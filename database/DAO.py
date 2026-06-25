from database.DB_connect import DBConnect
from model.artist import Artist


class DAO():
    def __init__(self):
        pass

    @staticmethod
    def getAllCountries():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct c.Country as paesi
from customer c 
order by c.Country asc
"""
        cursor.execute(query)

        for row in cursor:
            result.append(row['paesi'])
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllNodes(state, righemin):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """
        select distinct ar.ArtistId as ArtistId, ar.Name as Name
from customer c, invoice i, invoiceline i2, track t, album al, artist ar
where c.CustomerId =i.CustomerId and i2.InvoiceId =i.InvoiceId 
and i2.TrackId =t.TrackId and t.AlbumId =al.AlbumId and al.ArtistId =ar.ArtistId 
and c.Country =%s
group by ar.ArtistId, ar.Name
    having count(*) >= %s
"""
        cursor.execute(query,(state, righemin,))

        for row in cursor:
            result.append(Artist(**row))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getAllEdges(state):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """
        select arA.ArtistId as idA, arB.ArtistId as idB
from customer c,
     invoice iA, invoiceline ilA, track tA, album alA, artist arA,
     invoice iB, invoiceline ilB, track tB, album alB, artist arB
where c.CustomerId = iA.CustomerId
  and ilA.InvoiceId = iA.InvoiceId
  and ilA.TrackId = tA.TrackId
  and tA.AlbumId = alA.AlbumId
  and alA.ArtistId = arA.ArtistId
  and c.CustomerId = iB.CustomerId
  and ilB.InvoiceId = iB.InvoiceId
  and ilB.TrackId = tB.TrackId
  and tB.AlbumId = alB.AlbumId
  and alB.ArtistId = arB.ArtistId
  and c.Country = %s
  and arA.ArtistId <> arB.ArtistId
  and iA.InvoiceDate < iB.InvoiceDate
group by arA.ArtistId, arB.ArtistId
"""
        cursor.execute(query,(state,))
        for row in cursor:
            result.append(row)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def getPeso(idA,idB,state):
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)

        query = """
select count(distinct c.CustomerId) as peso
from customer c, invoice i, invoiceline i2, track t, album al, artist ar,
customer c1, invoice i1, invoiceline i3, track t1, album al1, artist ar1
where c.CustomerId =i.CustomerId and i2.InvoiceId =i.InvoiceId 
and i2.TrackId =t.TrackId and t.AlbumId =al.AlbumId and al.ArtistId =ar.ArtistId 
  and ar.ArtistId = %s and c1.CustomerId =i1.CustomerId and i3.InvoiceId =i1.InvoiceId 
and i3.TrackId =t1.TrackId and t1.AlbumId =al1.AlbumId and al1.ArtistId =ar1.ArtistId 
  and ar1.ArtistId =  %s and  c1.CustomerId =c.CustomerId and c.Country = %s
and i.InvoiceDate < i1.InvoiceDate """

        cursor.execute(query,(idA,idB,state))

        row = cursor.fetchone()
        peso = row["peso"]

        cursor.close()
        cnx.close()

        return peso

