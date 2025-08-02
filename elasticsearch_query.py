import json, csv, sys

from elasticsearch import Elasticsearch

es=Elasticsearch('http://localhost:9200')

res=es.search(index="metricbeat-*", body={
  "query": {
    "match": {
      "tags": "10.75.250.39"
    }
  }
})

print(res)