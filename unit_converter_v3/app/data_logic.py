import os
import json
from datetime import datetime

class data_conv_class:
    def __init__(self):
        self.next_id = 0
        # Checking the data file exists
        os.makedirs("data", exist_ok=True) 

        # Creating the conversions file if it doesnt exist
        if not os.path.exists("data/conversions.json"):
            with open("data/conversions.json", "w") as file:
                json.dump([], file)
        
        self.conv_hist = self.load_json("data/conversions.json")
        if self.conv_hist:
            self.next_id = max(item["id"] for item in self.conv_hist) + 1
        else:
            self.next_id = 0

        self.conv_hist = self.remove_items_by_date(self.conv_hist, datetime.now().strftime("%d/%m/%Y"))        
        
    def add_item(self, measure, item_from: str, item_to: str, num_from: int, num_to: int):
        new_item = {
            "id": self.next_id,
            "measure": measure,
            "item_from": item_from,
            "item_to": item_to,
            "num_from": num_from,
            "num_to": num_to,
            "time": datetime.now().strftime("%d/%m/%Y")
        }
        self.conv_hist.append(new_item)
        self.next_id += 1
        with open("data/conversions.json", "w") as file:
            json.dump(self.conv_hist, file, indent=4)
    
    # Loading the file
    @staticmethod
    def load_json(path):
        if os.path.getsize(path) == 0:  
            return []
        with open(path, "r") as file:
            return json.load(file)
        
    @staticmethod
    def remove_items_by_date(conv_hist, date_str, path="data/conversions.json"):
    # Remove items with matching date
        updated_hist = [
            item for item in conv_hist
            if item['time'] == date_str
        ]
        # Overwrite the file with updated list
        with open(path, "w") as file:
            json.dump(updated_hist, file, indent=4)
        return updated_hist


