

from datetime import datetime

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

        current_dt = datetime.now()
        
        self.date_added = current_dt.date()

    def __str__(self):
        return f"Title: {self.title} \nAuthor: {self.author} \nStatus: {self.status} \nRating: {self.rating} \nDate_Added: {self.date_added}"

    #to convert the class object inot dictionary
    def to_dict(self):
          return { 
                "Title": self.title, 
                "Author": self.author, 
                "Status": self.status, 
                "Rating": self.rating, 
                "Date_added": self.date_added.isoformat() }

    #to convert the dictionary inot class object
    @classmethod
    def from_dic(cls, data):
            book = cls(
                title = data["Title"],
                author = data["Author"],
                status = data["Status"],
                rating = data["Rating"],
            )

            book.date_added = datetime.datetime.fromisoformat(data["date_added"])

            return book 

