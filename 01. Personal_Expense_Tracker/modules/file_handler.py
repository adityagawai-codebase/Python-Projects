import json
import os

def load_data():
    if not os.path.exists('expense.json'):
        return []

    try:
        #Extract data from json file and store in data
        with open('expense.json','r+', encoding='utf-8') as f:
            data = json.load(f)
            print('data laoded succefully')
            return data

    except json.JSONDecodeError:
        print("Json file is empty")
        return []

def save_data(data):

    try:
        #Saving the data back to json
        with open('expense.json','w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

            print("Data Succefully Save!!")

    except FileNotFoundError:
        print("there is no such file")
