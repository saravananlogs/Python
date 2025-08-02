from elasticsearch import Elasticsearch
es=Elasticsearch('http://localhost:9200')
search=es.search(index='metricbeat-7.2.0', filter_path= ['hits.hits._*'])