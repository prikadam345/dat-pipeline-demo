import csv
import os
def read_csv(file_path: str):
    """Reads a csv file and returns its content as a list of dictionaries """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"The file at {file_path} does not exist.")
    with open(file_path,mode='r',encoding='utf-8') as file :
        reader=csv.DictReader(file)
        return list(reader)
        
        