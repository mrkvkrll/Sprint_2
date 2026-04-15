# Создай класс Movies:
# проинициализируй в нём пустой список self.movies через конструктор;
# добавь метод add_movie(). Он будет принимать параметр movie и добавлять его в конец списка self.movies.
# Создай два дочерних класса — Comedy и Drama. Они наследуют метод add_movie(). 
# Метод этих классов должен принимать параметр movie и добавлять его в конец списка self.movies. 
# Затем возвращать записи вида Комедии: '[]' и Драмы: '[]' соответственно.
# Вызови метод add_movie() для объекта Comedy(). Входной параметр — 'Большой куш'. Выведи на экран результат.
# Вызови метод add_movie() для объекта Drama(). Входной параметр — 'Оружейный барон'. Выведи на экран результат.

class Movies:
    def __init__(self):
        self.movies = []
    def add_movie(self, movie):
        self.movies.append(movie)
    
class Comedy(Movies):
    def __init__(self):
        Movies.__init__(self)

    def add_movie(self, movie):
        self.movies.append(movie)
        print(f'Комедии: {self.movies}')


class Drama(Movies):
    def __init__(self):
        Movies.__init__(self)

    def add_movie(self, movie):
        self.movies.append(movie)
        print(f'Драмы: {self.movies}')


comedy = Comedy()
comedy.add_movie('Большой куш')
drama = Drama()
drama.add_movie('Оружейный барон')