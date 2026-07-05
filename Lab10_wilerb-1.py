from pathlib import Path
import string

class WorldAnalyser:
    def __init__(self, filepath):
        self.__filepath = Path(filepath)
        self.__world_freq = {}
    def process_file(self):
        try:
            if self.__filepath.exists():
                print(f"processing {self.__filepath}")

            with self.__filepath.open() as file:
                trans_table = str.maketrans("", "" , string.punctuation)
                for line in self.__filepath:
                    line = line.tranlate(trans_table)
                    line = line.lower()
                    line = line.split

        except:
            print("Sorry your file cannot be reached ")
            return False 
        


    

 



def main():
    while True:

        print("--- Word Analyzer ---")
        print("Please select a file to analyze:")
        print("1. Princess Mars")
        print("2. Tarzan")
        print("3. Treasure Island")
        print("4. Monte Cristo  (Chapter 1")
        print("5. Exit")

        user_input = input("Enter your choice")

        stories = {1: Path("princess_mars.txt"),  
                2: Path("Tarzan.txt"),
                3: Path("treasure_island.txt"),
                4: Path("monte_cristo.txt")}
        
        if user_input == 1:
            break 
        elif user_input == 2:
            break 
        elif user_input == 3:
            break 
        elif user_input == 4:
            break 
        elif user_input == 5:
            break
        
        else:
            print("*You must Enter a number  between 1-5 !! ")
    

print(string.punctuation)