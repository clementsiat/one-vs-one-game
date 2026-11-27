
class Room():
    def __init__(self, background, type, room_number):
        
        self._background = background
        self._type = type
        self._room_number = room_number

    def draw(self, screen):
        screen.blit(
            self._background,
            (0, 0)
        )

        text_surface = my_font.render(
            'Niveau = ' + str(level_manager.get_level()),
            False,
            (255, 255, 255)
        )
        screen.blit(
            text_surface,
            (0, 50)
        )
    
        text_gold = my_font.render(
            'Gold = ' + str(main_player.get_gold()),
            False,
            (255, 215, 0)
        )
        screen.blit(
            text_gold,
            (0, 90)
        )