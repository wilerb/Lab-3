from pathlib import Path
import string

class WorldAnalyser:
    def __init__(self, filepath):
        self.__filepath = Path(filepath)
        self.__world_freq = {}
    def process_file(self):
        try:
            if self.__filepath.exists():
                print(f"\n Processing {self.__filepath}")

            with self.__filepath.open(encoding="utf-8") as file:
                extra_punctuation = chr(8220) + chr(8221) + chr(8216) + chr(8217) + chr(8226)
                all_punctuation = string.punctuation + extra_punctuation
                trans_table = str.maketrans("", "", all_punctuation)
                for line in file:
                    line = line.translate(trans_table)
                    line = line.lower()
                    words = line.split()
                    for i in words:
                        if i  in self.__world_freq:
                         self.__world_freq[i] += 1 
                        else:
                            self.__world_freq[i] = 1 
            return True             


        except:
            print(f"\n*SORRY THE FILE '{self.__filepath}' COULD NOT BE REACHED\n ")
            return False 
    
    def print_report(self):
        sorted_dict = sorted(self.__world_freq)
        for i in sorted_dict :
            print(f"{i} :: {self.__world_freq[i]} ")
    
        


    

 



def main():
    while True:

        print("\n--- Word Analyzer ---")
        print("Please select a file to analyze:")
        print("1. Princess Mars")
        print("2. Tarzan")
        print("3. Treasure Island")
        print("4. Monte Cristo")
        print("5. Exit")

        user_input = input("Enter your choice(1-5): ")

        stories = {"1": "princess_mars.txt",  
                "2": "Tarzan.txt",
                "3": "treasure_island.txt",
                "4": "monte_cristo.txt"}
        
        if user_input == "5":
            print(" \nThank You For Using Our Program!!\n")

            break
            
        if user_input in stories:
            file_name = stories[user_input]
            analyzer = WorldAnalyser(file_name)
            
            if analyzer.process_file():
                analyzer.print_report()
        
        else:
            print("\n*YOU MUST ENTER A NUMBER 1-5 !!\n ")
        input("Press Enter to continue")
    
main()