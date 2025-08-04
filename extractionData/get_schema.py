import requests
import pandas as pd
import os
# import pytz
from p import query_params
# from datetime import datetime
# from data_to_postgres import data_to_postgres

# from producer import send_to_kafka
# START_YEAR = query_params.get("starttime") 
# END_YEAR = query_params.get("endtime")
# PATH = r"C:\Users\SohamKore\Desktop\Tasks\trial2"


URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"
# if not os.path.exists(PATH):
#     os.makedirs(PATH)


class GetSchema:
    # fetching the data function 
    def __init__(self):
        self.query_params = query_params
        self.URL = URL
        # self.PATH = PATH


    def get_data_real_time(self):
        response = requests.get(self.URL,params=self.query_params)
        if response.status_code==200:
            print("Successful")
        else:
            print(f"Error {response.status_code}")
        return response.json()
    
  # flattens json data by getting required params
    def flatten_json(self,data):
        l=[]
        for d in data['features']:
            dic={
            "id":d.get("id"),
            "mag" : d.get('properties',[]).get('mag',[]),
            "place": d.get('properties',[]).get("place",[]),
            "time" : d.get('properties',[]).get("time",[]),
            "updated" : d.get('properties',[]).get("updated",[]), 
            "tz" : d.get('properties',[]).get("tz",[]),
            "url" :d.get('properties',[]).get("url",[]),
            "felt" : d.get('properties',[]).get("felt",[]),
            "alert" : d.get('properties',[]).get("alert",[]),
            "status" : d.get('properties',[]).get("status",[]),
            "tsunami" : d.get('properties',[]).get("tsunami",[]),
            "sig" : d.get('properties',[]).get("sig",[]),
            "code" :d.get('properties',[]).get("code",[]),
            "type" : d.get('properties',[]).get("type",[]),
            "title" :d.get('properties',[]).get("title",[]),
            "g_type":d.get("geometry",[]).get("type",[]),
            "latitude":d.get("geometry",[]).get("coordinates",[])[1],
            "longitude":d.get("geometry",[]).get("coordinates",[])[0],
            "dept":d.get("geometry",[]).get("coordinates",[])[2]
            }
            l.append(dic)
        return l
