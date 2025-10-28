import json

class FileReader:
    def __init__(self,file_path):
        self.file_path=file_path


    def read_file(self):
        with open(self.file_path , "r") as input_file:
            data=json.load(input_file)
        return data
    
    def print_input_file(self):
        data=self.read_file()
        for entry in data:
            print(entry)
        


    
    