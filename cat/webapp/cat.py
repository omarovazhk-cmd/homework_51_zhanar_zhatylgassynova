import random

class Cat:
    def __init__(self, name):
        self.name = name
        self.age = 1
        self.fullness = 40
        self.happiness = 40
        self.is_sleeping = False

    def _normalize_stats(self):
        self.fullness = max(0, min(self.fullness, 100))
        self.happiness = max(0, min(self.happiness, 100))

    def feed(self):
        if not self.is_sleeping:
            self.fullness += 15
            self.happiness += 5
            if self.fullness > 100:
                self.fullness = 70
                self.happiness -= 30
        self._normalize_stats()

    def play(self):
        if not self.is_sleeping:
            self.happiness += 15
            self.fullness -= 10
            if random.randint(1, 3) == 1:
                self.happiness -= 30
        else:
            self.happiness -= 5
        self._normalize_stats()

    def sleep(self):
        self.is_sleeping = True
        self.fullness -= 5
        self.happiness += 5
        self._normalize_stats()

    def wake_up(self):
        self.is_sleeping = False

    @property
    def avatar(self):
        if self.happiness > 70:
            return 'img/cat3.jpeg'
        elif self.happiness > 30:
            return 'img/cat2.jpeg'
        else:
            return 'img/cat1.jpeg'