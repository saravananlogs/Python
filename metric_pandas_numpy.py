import numpy as np
import pandas
from elasticsearch import Elasticsearch
import json

total_docs=1
elastic_client=Elasticsearch('http://localhost:9200')
response=elastic_client.search(index='metricbeat-*', body={}, size=total_docs)

elastic_docs=response['hits']['hits']

print("document returned:", len(elastic_docs))

# for key, val in response['hits'].items():
#     if key == "hits":
#         for num, doc in enumerate(val):
#             print(num, '---->', doc, "\n")

"""
STORE THE ELASTICSEARCH INDEX'S FIELDS IN A DICT
"""

fields={}
for num, doc in enumerate(elastic_docs):
#     pass
#
    source_data = doc["_source"]
    for key, val in source_data.items():
        try:
            fields[key]=np.append(fields[key], val)
        except KeyError:
            fields[key]=np.array([val])

for key, val in fields.items():
    print(key,"--->",val)
    print("NumPy array len:", len(val), "\n")

"""
CREATE A DATAFRAME OBJECT FROM ELASTICSEARCH
FIELDS DATA
"""

elastic_df=pandas.DataFrame(fields)
print('elastic_df:', type(elastic_df), "\n")
print(elastic_df)

json_data=elastic_df.to_json()
print("\n to_json() method:", json_data)

try:
    json.loads(json_data)
    print("\njson_data is a valid JSON string")
except json.decoder.JSONDecodeError as err:
    print("\njson.decoder.JSONDecodeError:", err)
    print("json_data is NOT a valid JSON string")

"""
CREATE SERIES OBJECTS FROM ELASTICSEARCH
DOCUMENTS
"""
elastic_series = {}
for num, doc in enumerate(elastic_docs):
    _id=doc["_id"]
    source_data=doc["_source"]
    elastic_series[_id]=pandas.Series()
    for field, value in source_data.items():
        elastic_series[_id].at[field] = value

for key, doc in elastic_series.items():
    print ("\nID:", key, "\n", doc)

