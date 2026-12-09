from database.DB_connect import DBConnect
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def read_all_stazioni():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query= "SELECT * FROM stazione"
                cursor.execute(query)
                result = []
                for row in cursor:
                    # result.append(row)
                    stazione = Stazione(row["id"], row["nome"], row["localita"], row["altitudine"], row["binari"],row["attiva"])
                    result.append(stazione)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def read_edges(year):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)

        try:
            query = """SELECT id_stazione1, id_stazione2 
                       FROM tratta
                       WHERE anno <= %s"""

            cursor.execute(query, (year,))  #year segnaposto

            for row in cursor:
                result.append(row)

            return result

        finally:
            cursor.close()
            conn.close()


    



