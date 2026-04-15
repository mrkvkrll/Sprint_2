class Results:
    def __init__(self,victories, draws, losses):
        self.victories = victories
        self.draws = draws
        self.losses = losses


class Football(Results):
    def __init__(self, victories, draws, losses):
        Results.__init__(self, victories, draws, losses)

    def number_of_wins(self):
        print(f'Футбольных побед: {self.victories}')

    def number_of_draws(self):
        print(f'Футбольных ничьих: {self.draws}')

    def number_of_losses(self):
        print(f'Футбольных поражений: {self.losses}')

    def total_points(self):
        self.total_points = self.victories * 3 + self.draws
        print(f'Общее количество очков: {self.total_points}')


class Hockey(Results):
    def __init__(self, victories, draws, losses):
        Results.__init__(self, victories, draws, losses)

    def number_of_wins(self):
        print(f'Хоккейных побед: {self.victories}')

    def number_of_draws(self):
        print(f'Хоккейных ничьих: {self.draws}')

    def number_of_losses(self):
        print(f'Хоккейных поражений: {self.losses}')

    def total_points(self):
        self.total_points = self.victories * 3 + self.draws
        print(f'Общее количество очков: {self.total_points}')


football_team = Football(2, 2, 2)
hockey_team = Hockey(3, 3, 3)
for team in (football_team, hockey_team):
    team.total_points()
