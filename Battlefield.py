from Room import Room
from personnage_manager import PersonnageManager
import random
class Battlefield(Room):
    def __init__(self, background, type, room_number):
        super().__init__(background, type, room_number)
        self._pm = PersonnageManager()

    def nombre_enemies(self):
        nb_enemy = random.randint(self._room_number +1, self._room_number +2)
        return nb_enemy

        nombre = level_manager.nombre_enemies()

        self._pm.generate_wave(
            (WIDTH, HEIGHT),
            wm,
            nombre_enemies
        )
                