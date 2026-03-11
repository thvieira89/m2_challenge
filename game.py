# Character: Mother class - hero / enemy
# Hero: User controlled
# Enemy: User enemy


class Character:
    def __init__(self, name, health, level):
        self.__name = name
        self.__health = health
        self.__level = level

    def get_name(self):
        return self.__name

    def get_health(self):
        return self.__health

    def get_level(self):
        return self.__level

    def show_stats(self):
        return f"Name: {self.get_name()}\nHealth: {self.get_health()}\nLevel: {self.get_level()}"

    def attack(self, target):
        target.__health -= self.__level * 10
        print(f"{self.__name} attacks {target.__name} for {self.__level * 10} damage!")

    def is_alive(self):
        return self.__health > 0

    def __str__(self):
        return f"{self.__name}: {self.__health} HP"


class Hero(Character):
    def __init__(self, name, health, level, skill):
        super().__init__(name, health, level)
        self.__skill = skill

    def get_skill(self):
        return self.__skill

    def show_stats(self):
        return f"{super().show_stats()}\nSkill: {self.get_skill()}\n"


class Enemy(Character):
    def __init__(self, name, health, level, type):
        super().__init__(name, health, level)
        self.__type = type

    def get_type(self):
        return self.__type

    def show_stats(self):
        return f"{super().show_stats()}\nType: {self.get_type()}\n"


hero = Hero(name="Hero", health=100, level=5, skill="Fireball")
print(hero.show_stats())
enemy = Enemy(name="Bat", health=50, level=3, type="Flying")
print(enemy.show_stats())
