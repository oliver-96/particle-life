import random
import pygame as pg
import numpy as np

from sim_config.setup_schema import SIM_WIDTH, SIM_HEIGHT, DRAG, MAX_DISTANCE, RADIUS, DT, FORCE_FACTOR

GRID_SIZE = MAX_DISTANCE * 1.25

max_width_cell = int(SIM_WIDTH // GRID_SIZE) - 1
max_height_cell = int(SIM_HEIGHT // GRID_SIZE) - 1

num_cells_x = int(SIM_WIDTH // GRID_SIZE)
num_cells_y = int(SIM_HEIGHT // GRID_SIZE)

LIFE_SPAN_MAX = 800
LIFE_SPAN_MIN = 600

class Food:
    food_list = []
    def __init__(self):
        self.respawn()

        Food.food_list.append(self)

    def respawn(self):
        self.grid_x = random.randint(0, max_width_cell)
        self.grid_y = random.randint(0, max_height_cell)
        self.food_grid_key = self.grid_y * num_cells_x + self.grid_x

        self.centre_x = self.grid_x * GRID_SIZE + GRID_SIZE // 2
        self.centre_y = self.grid_y * GRID_SIZE + GRID_SIZE // 2
        self.food_pos = np.array([self.centre_x, self.centre_y], dtype=np.float32)
        self.life = random.randint(LIFE_SPAN_MIN, LIFE_SPAN_MAX)

    def update(self):
        self.life -= 1
        if self.life <= 0:
            self.respawn()
    
    def draw(self, screen):
        pg.draw.rect(screen, (0, 255, 0), (self.grid_x * GRID_SIZE, self.grid_y * GRID_SIZE, GRID_SIZE, GRID_SIZE), width=1)
        pg.draw.circle(screen, (0, 0, 0), (self.centre_x, self.centre_y), 5)
    
    @classmethod
    def create_food_items(cls, num_items):
        for _ in range(num_items):
            cls()
        return cls.food_list

    @classmethod
    def update_all(cls):
        for food_item in cls.food_list:
            food_item.update()
    
    @classmethod
    def draw_all(cls, screen):
        for food_item in cls.food_list:
            food_item.draw(screen)
