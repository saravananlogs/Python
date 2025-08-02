import json
import pandas as pd

response= ''
json_data=json.loads(response)

all_frames=[]
for k, v in json_data.items():
    df = pd.DataFrame(v)
    df['metricbeat']=k
    all_frames.append(df)

final_data=pd.concat(all_frames).set_index('metricbeat')

print(final_data)
