#======== BOOK_MODEL ========


from dataclasses import dataclass, field
from uuid import UUID, uuid4
from datetime import datetime

#------ Category_Import ------

from category import Category


@dataclass(frozen=True)
class Book:

    title: str
    author: str
    category : Category
    published_year: int
    isbn: str | int | None = None
    id: UUID = field(default_factory=uuid4)


    def __post_init__(self):

        if self.published_year < 1 or self.published_year > datetime.now().year:

            raise ValueError("Invalid published_year, must be between 1 and now.")
        
        if not self.title.strip():

            raise ValueError("Title cannot be empty.")
        

        if self.isbn is not None and (len(self.isbn) not in [10, 13]):

            raise ValueError("Invalid ISBN, it must be 10 or 13 digits.")
        
        if not isinstance(self.category, Category):

            raise TypeError("Category isnt valid.")
        
        if not isinstance(self.id, UUID):

            raise TypeError("Invalid ID.")