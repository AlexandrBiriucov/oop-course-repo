import json

class FileReader:
    def __init__(self,file_path):
        self.file_path=file_path


    def read_file(self):
        with open(self.file_path , "r") as input_file:
            data=json.load(input_file)
        return data
    


    




    
    # def print_input_file(self):
    #     data=self.read_file()
    #     # for entry in data:
    #     #     print(entry)


    #     #printing data separately
    #     print(data[1])  
    #     print(data[2])
    #     print(data[3]["originPlanet"])
    #     for i in range(200):
    #         print(data[i])


    #     #modified data
    #     data[1]["age"]+=10
    #     print(data[1])


        

        
    
    