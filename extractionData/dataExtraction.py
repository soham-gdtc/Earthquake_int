import pandas as pd

# from p import query_params
# from datetime import datetime
# from data_to_postgres import data_to_postgres
from get_schema import GetSchema

# from producer import send_to_kafka
# START_YEAR = query_params.get("starttime") 
# END_YEAR = query_params.get("endtime")
# PATH = r"C:\Users\SohamKore\Desktop\Tasks\trial2"


# URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"
# if not os.path.exists(PATH):
#     os.makedirs(PATH)
schema = GetSchema().flatten_json(data=GetSchema().get_data_real_time())

# schema = sch.flatten_json(data=sch.get_data_real_time())
class DataExt:
    def __init__(self):
        self.schema = schema
    
    def get_dataFrame(self):
        return pd.DataFrame(self.schema)
    
sch = GetSchema()
extractedData = DataExt()
print(extractedData.get_dataFrame())
