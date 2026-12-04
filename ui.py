import pygame

from config import COLOURS, NUM_TYPES

"""colours for the menu, the hover colour is a bit lighter then the button colour so you can tell when they are hovering above it
the neutral, attract and repel colours are to indicate the attraction/repulsion in the matrix box"""
TEXT_COLOUR = (230, 230, 235)
BUTTON_COLOUR = (60, 60, 75)
BUTTON_HOVER_COLOUR = (85, 85, 105)
TRACK_COLOUR = (90, 90, 110)
KNOB_COLOUR = (210, 210, 225)

NEUTRAL_COLOUR = (70, 70, 80)
ATTRACT_COLOUR = (60, 200, 90)
REPEL_COLOUR = (220, 60, 60)

class Button:
    """making a clickable button class"""

    def __init__(self, x, y, w, h, text):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text

    def button_clicked(self, event):
        """Return True if the button is clicked, only counts if it was just pressed and the left mouse click, which is 1 in pygame"""
        return (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos))

    def draw(self, screen, font):
        """makes the buttons lighter is the mouse is on it, font.render turns the words into a picture
        that blit puts on the middle of the button"""
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            colour = BUTTON_HOVER_COLOUR
        else:
            colour = BUTTON_COLOUR
        pygame.draw.rect(screen, colour, self.rect)

        label = font.render(self.text, True, TEXT_COLOUR)

        screen.blit(label, label.get_rect(center = self.rect.center))

class Slider:
    """making an interactable slider with a circle that can be dragged to change the value of something"""
    def __init__(self, x, y, w, min_val, max_val, value, label):
        """dragging is if the user is holding the mouse down on the slider, as pygame only tells you if it is being pressed, moved or let go seperatley
        hit_rect is a box on top of the circle, like a hitbox for the slider"""
        self.x = x
        self.y = y
        self.w = w
        self.min_val = min_val
        self.max_val = max_val
        self.value = value
        self.label = label
        self.dragging = False

        self.hit_rect = pygame.Rect(x-10, y-12, w + 20, 24)

    def value_to_x(self):
        """if the slider is dragged to a position x, fraction is the proportion along the width of the slider,
        like if fraction = 0.5, and start = 0, max = 500, then x is 250 as (250-0)/(500-0) = 0.5"""
        fraction = (self.value - self.min_val)/(self.max_val-self.min_val)
        return self.x + (fraction)*(self.w)

    def x_to_value(self, mouse_x):
        """keeps the mouse value between the left and right side of the slider and also rounds the slider value as you cannot have half a particle
        so far I only plan on making a particle num slider, so I can just have it round the value"""
        mouse_x = max(self.x, min(mouse_x, self.x + self.w))
        fraction = (mouse_x-self.x)/self.w
        return round(self.min_val + fraction * (self.max_val - self.min_val))

    def sliderClick(self, event):
        """return true if the slider was used (a value changed), initalizes and stops dragging when letting go and grabbing the slider
        returns the state of the person grabbing the slider, returns false if the value stays the same as before"""
        original_value = self.value

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.hit_rect.collidepoint(event.pos):
                self.dragging = True
                self.value = self.x_to_value(event.pos[0])
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.dragging = False
        elif event.type == pygame.MOUSEMOTION and self.dragging:
            self.value = self.x_to_value(event.pos[0])

        return self.value != original_value

    def draw(self, screen, font):
        """draws the words 32 pixels above the slider just as a title for the slider"""
        text = font.render(f"{self.label}: {self.value}", True, TEXT_COLOUR)
        screen.blit(text, (self.x, self.y - 32))

        pygame.draw.line(screen, TRACK_COLOUR, (self.x, self.y), (self.x + self.w, self.y), 4)
        pygame.draw.circle(screen, KNOB_COLOUR, (int(self.value_to_x()), self.y), 9)

class MatrixVisual:
    """will show the 4x4 grid of attraction/repulsion numbers"""
    def __init__(self, x, y, cell_size, sim):
        self.x = x
        self.y = y
        self.cell_size = cell_size
        self.sim = sim

    def value_to_colour(self, v):
        """if v is the input, it becomes green when v>0 and red when v<0, and grey when v=, I tried to make a fading effect
        by making the colour be gray + (target - gray)*amount, which fades to red for v<0 and fades to green for v>0, then it converts the list
        to a tuple, as that is the format of RGB colours"""
        if v >= 0:
            target = ATTRACT_COLOUR
            amount = v
        else:
            target = REPEL_COLOUR
            amount = -v

        colour = []
        for i in range(3):
            colour.append(int(NEUTRAL_COLOUR[i]+(target[i] - NEUTRAL_COLOUR[i])*amount))
        return tuple(colour)

    def draw(self, screen, font):
        """first creates a coloured dot above each column and to the left of each row, which indicates the colour of particle
        that has interactions with others, so if you wants to find the attraction value for red-yellow, find red on the y axis
        and yellow on the corresponding x axis, and you see how red interacts with yellow"""
        size = self.cell_size
        dot_radius = size // 5

        for i in range(NUM_TYPES):
            centre = i * size + size // 2
            pygame.draw.circle(screen, COLOURS[i], (self.x + centre, self.y - size // 2), dot_radius)
            pygame.draw.circle(screen, COLOURS[i], (self.x - size // 2, self.y + centre), dot_radius)

        """all the cells are drawn for all the squares, where they are assigned their matrix values, then each one has the text of its actual value listed
        the size-4 leaves a small gap between the squares so it looks a bit better"""
        for row in range(NUM_TYPES):
            for col in range(NUM_TYPES):
                value = self.sim.matrix[row][col]
                cell = pygame.Rect(self.x + col * size, self.y + row * size, size - 4, size - 4)
                pygame.draw.rect(screen, self.value_to_colour(value), cell)

                text = font.render(f"{value:.2f}", True, TEXT_COLOUR)
                screen.blit(text, text.get_rect(center=cell.center))
