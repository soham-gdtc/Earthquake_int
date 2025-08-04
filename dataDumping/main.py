from extractionData.dataExtraction import DataExt
from dataDump import DataPublisher

if __name__=="__main__":
    o1 = DataExt.get_dataFrame() # dataframe
    print(o1)
