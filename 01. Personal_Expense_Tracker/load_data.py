import json
import os

def save_data(data):

    with open('expense.json','w') as f:

        json.dump(data, f, indent=4, ensure_ascii=False)

        print('Data Succefully Save!')


def load_data():

    try:
        with open('expense.json','r', encoding='utf-8') as f:
            data = json.load(f)
            print("Data Succefully Load!")

            return data
        
    except FileNotFoundError:

        return "File not found"

print(load_data())
