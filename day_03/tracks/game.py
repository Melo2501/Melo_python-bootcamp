# Character
from abc import abstractclassmethod, ABC, abstractmethod


class   Character(ABC):
        def __init__(self, character_id, name, health =100, energy = 50):
            self.character_id = character_id
            self.name = name
            self._health = health
            self._energy = energy
            self.max_energy = energy

        def spend_energy(self, cost):
            if self._energy < cost:
                raise InsufficientEnergyError()
            self._energy-=cost

        def heal(self,amount):
            heal = 10 + amount
            self._health += heal

        @abstractmethod
        def use_skill(self, target):
                raise NotImplementedError()

        def take_damage (self,amount):
            attack = 10 + amount
            self._health -= attack

        def rest(self):
            self._energy = self.max_energy

        def rename (self,new_name):
            if not new_name.strip():
                raise ValueError ("Name cannot be empty")
            self.name = new_name.strip()

        def __str__(self):
            return  f"{self.character_id}, {self.name}, {self._health}"


class InsufficientEnergyError(Exception):
    pass

class Knight(Character):
        def use_skill(self,target):
            self._energy -=20
            target.take_damage(25)
            return f"Power Strike!"



class Mage(Character):
        def __init__(self, character_id, name, health =70, energy = 80):
           super().__init__(character_id, name,health, energy)

        def use_skill(self, target):
            self._energy -= 35
            target.take_damage(40)
            return  f"Fireball!"


aria = Knight("C001", "Aria")  # TODO: Character("C001", "Aria")
bram = Mage("C002", "Bram")  # TODO: Character("C002", "Bram", health=70)

aria.take_damage(30)
aria.heal(10)
bram.rename("Bram the Wise")

print(aria)
print(bram)
