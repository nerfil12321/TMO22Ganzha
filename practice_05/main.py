class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def add_pages(self, amount):
        self.pages += amount
        return self.pages

a = Book("Сказки", 8)
b = Book("Рассказы", 5)

print(a.title, a.pages)
print(b.title, b.pages)
print(a.add_pages(4))
print(a.pages, b.pages)