import json
from pandas import DataFrame
from elasticsearch import Elasticsearch
es = Elasticsearch([{'host': 'localhost', 'port':'9200' }])
#es.indices.refresh(index='metricbeat-7.2.0-2019.07.09-000001')
search=es.search(index='metricbeat-7.2.0', filter_path= [
    'hits.hits._source.system.memory.actual.free',
    'hits.hits._source.system.memory.actual.used'
    ])
report=DataFrame(search, columns=[])
with open('metrics2.json', 'w') as data:
    json.dump(search, data, sort_keys=True, indent=4)
#export_excel=report.to_excel (r'C:\Users\e5488541\Desktop\utilization.xlsx', index='metricbeat-7.2.0', header=True)