import pandas as pd
from sqlalchemy import create_engine
from confluent_kafka import Producer
    

class DataPublisher:
    def __init__(self,df,filepath_parquet,postgres_table_name,topic):
        self.df = df
        self.filepath_parquet = filepath_parquet
        self.postgres_table_name = postgres_table_name
        self.topic = topic


    def to_parquet(self,data,filepath):
        print("in to_parquet function")
        # df= pd.DataFrame(data)
        df = data
        # send_to_kafka(df)
        # print("sending data to postgres")
        # data_to_postgres(dataframe=df)
        # print("data sent to postgres")
        df_par = df.to_parquet(filepath)
        return df_par
    

    def data_to_postgres(self,data):
        df= data
        engine = create_engine('postgresql://admin:password@localhost:5432/project_db')
        return df.to_sql(self.postgres_table_name,engine,if_exists='append',index=False)
    


    def delivery_report(self,err, msg):
        if err is not None:
            print(f"Delivery failed: {err}")
        else:
            print(f"Message delivered to {msg.topic()}")

    def send_to_kafka(self,df, topic):
        conf = {
        'bootstrap.servers': 'localhost:29092'
        }
        producer = Producer(conf)

        for _, row in df.iterrows():
            producer.produce(
                topic=topic,
                key=str(row['id']),  
                value=row.to_json(),  
                callback=self.delivery_report
            )
        producer.flush()

    # class DataPublisher:
        # def init(self,df):
            # self.df =df

