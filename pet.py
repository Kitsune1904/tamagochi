from instr import *

class Pet():
    def __init__(self, name, color):
        self.name = name
        self.color = color
        self.food = START_VALUE
        self.fun = START_VALUE
        self.energy = START_VALUE
        self.ticks = 0
        self.sleeping = False
        self.just_ate = False
        self.message = ''
        
    def limit(self, value):
        """Не даємо показнику вийти за межі від 0 до MAX_VALUE."""
        if value < 0:
            return 0
        if value > MAX_VALUE:
            return MAX_VALUE
        return value

    
