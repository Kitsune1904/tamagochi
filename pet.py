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
    
    def days(self):
        '''Рахуємо час життя'''
        return self.ticks // TICKS_PER_DAY 

    def stage(self):
        """Повертає (назва віку, розмір картинки) для поточного дня."""
        name, size = STAGES[0][1], STAGES[0][2]
        for start_day, stage_name, stage_size in STAGES:
            if self.days() >= start_day:
                name, size = stage_name, stage_size
        return name, size
    
    def tick(self):
        '''керує щосекундними змінами'''
        self.ticks += 1
        self.just_ate = False
        self.message = ''
        if self.sleeping:
            self.energy = self.limit(self.energy + SLEEP_ENERGY_GAIN)
            self.food = self.limit(self.food - SLEEP_FOOD_LOSS)
            if self.energy == MAX_VALUE:
                self.sleeping = False
                self.message = txt_say_woke
        else:
            self.food = self.limit(self.food - FOOD_LOSS)
            self.fun = self.limit(self.fun - FUN_LOSS)
            self.energy = self.limit(self.energy - ENERGY_LOSS)
            if self.energy == 0:
                self.sleeping = True
                self.message = txt_say_fell_asleep

    def feed(self):
        if self.food > FULL_LIMIT:
            self.message = txt_say_full
        else:
            self.food = self.limit(self.food + FEED_FOOD)
            self.just_ate = True
            self.message = txt_say_eat

    def play(self):
        if self.energy < MIN_ENERGY_TO_PLAY:
            self.message = txt_say_tired
        else:
            self.fun = self.limit(self.fun + PLAY_FUN)
            self.energy = self.limit(self.energy - PLAY_ENERGY_COST)
            self.food = self.limit(self.food - PLAY_FOOD_COST)
            self.message = txt_say_play

    def toggle_sleep(self):
        self.sleeping = not self.sleeping
        if self.sleeping:
            self.message = txt_say_sleep
        else:
            self.message = txt_say_woke
    
    def is_alive(self):
        return self.food > 0 and self.fun > 0

    def is_grown(self):
        return self.days() >= WIN_DAYS
    
    def mood(self):
        """повертає частину назви картинки: happy, normal, sad, sleep, eat."""
        if self.sleeping:
            return 'sleep'
        if self.just_ate:
            return 'eat'
        lowest = min(self.food, self.fun, self.energy)
        if lowest < LOW_LEVEL:
            return 'sad'
        if lowest >= HIGH_LEVEL:
            return 'happy'
        return 'normal'
    
    def image_name(self):
        return self.color + '_' + self.mood() + '.png'
    
    def say(self):
        """Що написати під картинкою: спершу відповідь на дію, потім — найважливіше прохання."""
        if self.message:
            return self.message
        if self.sleeping:
            return txt_say_sleep
        if self.food < LOW_LEVEL:
            return txt_say_hungry
        if self.fun < LOW_LEVEL:
            return txt_say_bored
        if self.energy < LOW_LEVEL:
            return txt_say_sleepy
        if self.mood() == 'happy':
            return txt_say_happy
        return txt_say_ok
