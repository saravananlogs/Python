from elasticsearch6 import Elasticsearch
import logging
es = Elasticsearch([ {'host': 'localhost', 'port': 9200} ])
#es.indices.create(index='first-index', ignore=400)
#es.indices.delete(index='test-index', ignore=[400, 404])
#es.cluster.health(wait_for_status='yellow', request_timeout=1)
# e1={
#     "first_name":"saravanan",
#     "last_name":"shanmugam",
#     "age": 27,
#     "about": "Love to play cricket",
#     "interests": ['sports','music'],
# }
# #search = es.search(index='first-index',filter_path=['hits.hits._*'])
# print(e1)
#res = es.index(index='megacorp',doc_type='employee',id=1,body=e1)
res=es.search(index='megacorp',filter_path=['hits.hits._*'])
print(res)
#es.delete(index='megacorp',doc_type='employee',id=1)