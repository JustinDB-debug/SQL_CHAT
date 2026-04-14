# module for retrieving sql results



import pyodbc

con_string = 'Driver={ODBC Driver 17 for SQL Server};Server=abaxdata.biz,5556;Database=northwind;UID=northwind;PWD=northwind123'

class sqlRetriever:

    def __init__(self):
        pass

    def get_results_as_json(self, sql:str):
        """
        Returns results of sql as json list, if invalid sql passsed an None returned
        :param sql:
        :return:
        """

        try:
            cxn = pyodbc.connect(con_string)
            cur = cxn.cursor()
            cur.execute(sql)
            results = cur.fetchall()
            # identify the column names as dict (index:column name)
            cols = {}
            ctr = 0
            for i in cur.description:
                cols[ctr] = i[0]
                ctr += 1
            print(cols)

            # generate results as list
            ret = []
            row_ctr = 1
            for result in results:
                this_result = {}
                this_result["__row_id"] = row_ctr
                for i in range(0, len(result)):
                    this_result[cols[i]]=result[i]
                ret.append(this_result)
                row_ctr += 1
            return ret
        except pyodbc.Error as ex:
            print(ex.args[0])
            print(ex.args[1])
            return []



