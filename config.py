#window
WIDTH = 1200
HEIGHT = 800
PANEL_WIDTH = 300
SIM_WIDTH = WIDTH - PANEL_WIDTH
SIM_HEIGHT = HEIGHT
FPS = 60

#Colours
COLOUR_NAMES = ["Red", "Yellow", "Blue", "Green"]
NUM_TYPES = len(COLOUR_NAMES)

RED = (230, 60, 60)
YELLOW = (240, 210, 60)
BLUE = (70, 130, 240)
GREEN = (70, 200, 90)
COLOURS = [RED, YELLOW, BLUE, GREEN]

SIM_BG_COLOUR = (10, 10, 15)
PANEL_BG_COLOUR = (35, 35, 45)  


#particles
DEFAULT_NUM_PARTICLES = 500
MIN_PARTICLES = 2
MAX_NUM_PARTICLES = 500
"""drawing size only, physically they are point like"""
PARTICLE_RADIUS = 3 

#physics
RADIUS_MAX = 100
"""BETA is a minimum distance for particles to be from each other,
so they do not get ontop of each other"""
BETA = 0.5
"""friction must be less than <= 1 or the particles will build infinite speed and that is not good"""
FRICTION = 0.9
FORCE_MAGNITUDE = 0.65

