

import datetime

class Book:

    def __init__(self, title, author , rating , status = "unread",):
        self.title = title
        self.author = author
        self.status = status

        if not isinstance(rating, int):
                    raise ValueError("Enter valid rating!!")
                    
        
        if  rating < 0 or rating  > 11:
            raise ValueError("Rating should be 0 to 10")
            
        self.rating = rating
        
        self.date_added = datetime.datetime.now()

    def __str__(self):
        return f"Title: {self.title} \nAuthor: {self.author} \nStatus: {self.status} \nRating: {self.rating}"

book = Book("Atomic Habit","Iron Man",10)

print(book)