# Data Extraction
# Import libraries for building functionalities
from abc import abstractmethod, ABC
from bs4 import BeautifulSoup
import requests
import os 

# Import libraries for data processing 
import pandas as pd 
import numpy as np 

# Data Extraction: TO DOs: 
#
#   - write abstract class DataExtractor: blueprint for other form of extraction (Image extraction, numerical extraction)
#   - write subclasses that inherit from DataExtractor: 
#       ImageExtractor: class that allows functionalities to extract image data
#       LabelExtractor: class that provides functionalities to extract labels crucial for model training 
#           this project scenario: labels = brand names
#       NumericalExtractor: extract numerical data 
#       TextualExtractor: extract textual data (textual features, tables, descriptions, URLs, etc.) 
#    - write a class DataValidator: validates the type of data and its accessibility #

# Constants for system configuration and file manipulation
RAW_DATA_PATH = r"C:\Development\Projects\MachineLearning\Consumer-Electronics-Recommender-System\data\raw_data"
PROJECT_PATH = r"C:\Development\Projects\MachineLearning\Consumer-Electronics-Recommender-System"


# Implement abstract class DataExtractor
class DataExtractor(ABC):
    # Define attributes needed for DataExtractor-class
    def __init__(self):
        pass 

    # Abstract method 1: extracting content
    @abstractmethod
    def extract(self):
        pass 

# Implement subclass ImageExtractor
class ImageExtractor(DataExtractor):
    # Define attributes needed for ImageExtractor
    def __init__(self):
        pass

    # Method 1: abstract images from web source
    def extract(self):
        pass

# Implement subclass LabelExtractor 
class LabelExtractor(DataExtractor):
    pass 

# Implement class DataValidator
class DataValidator:
    # Attributes assigned to DataValidator-class 
    def __init__(self):
        self.URL_LIST = []
        self.LINK_NAME_LIST = []
        self.STATUS_CODE_LIST = []
        self.validated_url_df = pd.DataFrame()

    # Method 1: validate data for one URL 
    def validate_url(self, url: str):
        # Build a response 
        response = requests.get(url)

        # Verify if URL is accessible for extraction
        if response.status_code == 200:
            print(f"Data Extraction is allowed. Status code = {response.status_code}")
            # html_content = response.text
            # write a function that stores the html content 


        else:
            print(f"Data Extraction is not allowed. Status Code = {response.status_code}")
        
        return response.status_code
    
    # Method 2: generate validated dataframe with overview of status code
    def generate_validated_df(self, filename: str):
        # Initialise file path 
        file_path = os.path.join(RAW_DATA_PATH, filename)
        
        # Collect the URLs 
        URL_LIST = []
        i = 0
        with open(file_path, "r") as file_content: 
            # Open the file 
            for line in file_content.readlines():
                URL_LIST.append(line)
                i += 1
                print(f"URL stores {i}")

        # Collect status codes after each URL check
        STATUS_CODE_LIST = []
        for url in URL_LIST:
            status_code = self.validate_url(url)
            STATUS_CODE_LIST.append(status_code)

        # Create a link name list for clearance
        LINK_NAMES_LIST = [f"Link {count}" for count in range(len(URL_LIST))]

        # Build a dataframe
        self.validated_url_df = pd.DataFrame()
        self.validated_url_df["LINK_NAME"] = LINK_NAMES_LIST
        self.validated_url_df["URL"] = URL_LIST
        self.validated_url_df["STATUS_CODE"] = STATUS_CODE_LIST
        self.validated_url_df = self.validated_url_df.drop(0, axis=0)

# Example code 
if __name__ == "__main__":
    pass 