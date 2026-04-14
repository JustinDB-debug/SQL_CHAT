# note atm we specify region in initialisation (maybe this should not be
from sqlRetriever import sqlRetriever
from sqlGenerator import sqlGenerator
from aiResponseGenerator import aiResponseGenerator

question = "what were my sales in 1998"

print("*** SQL FORMATION ***")
sql = sqlGenerator()
sql.region = "Cambridge"
sql.question = question
query = sql.get_sql()
print(query)

print("\n *** SQL RESULTS ***")
s = sqlRetriever()
results = s.get_results_as_json(query)
print(results)

print("\n *** ANSWER **")
ans = aiResponseGenerator()
ret = ans.get_response(results, question)
print(ret)


