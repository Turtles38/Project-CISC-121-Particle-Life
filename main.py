import pygame

from config import (WIDTH, HEIGHT, PANEL_WIDTH, FPS,
    COLOURS, SIM_BG_COLOUR, PANEL_BG_COLOUR,
    DEFAULT_NUM_PARTICLES, MIN_PARTICLES, MAX_NUM_PARTICLES, PARTICLE_RADIUS)

from simulation import Simulation
from ui import Button, Slider, MatrixVisual, TEXT_COLOUR

def draw_particles(screen, sim):
    """draws each particle as a small circle with randomly given colours (all equal odds), since menu is on the left
    the particles need to be shifted over by PANEL_WIDTH to be on the main screen (I am not sure why I did not just
    put the menu on the right but it is too late now)"""
    for p in sim.particles:
        pygame.draw.circle(screen, COLOURS[p.ptype], (PANEL_WIDTH + p.x, p.y), PARTICLE_RADIUS)

def draw_panel(screen, fonts, widgets, fps):
    """draws the menu panel on the left, the title, and I also put FPS at the bottom, if the widget is contained in MatrixVisual
    then it gets a smaller font, as there is a whole bunch of cells and the text needs to fit in the box"""
    title_font, font, small_font = fonts

    pygame.draw.rect(screen, PANEL_BG_COLOUR, (0,0, PANEL_WIDTH, HEIGHT))

    screen.blit(title_font.render("Particle Life", True, TEXT_COLOUR), (20, 70))

    for widget in widgets:
        if isinstance(widget, MatrixVisual):
            widget.draw(screen, small_font)
        else:
            widget.draw(screen, font)

    screen.blit(small_font.render(f"FPS: {fps:.0f}", True, TEXT_COLOUR), (20, HEIGHT - 30))

def main():
    """starts the pygame, starts the window and clock,"""
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Particle Life")
    clock = pygame.time.Clock()
    sim = Simulation(DEFAULT_NUM_PARTICLES)
    fonts = (pygame.font.Font(None, 36), pygame.font.Font(None, 24), pygame.font.Font(None, 18))

    """every widgets buttons or sliders positions are picked (this took long to pick the right spots)"""
    matrix_display = MatrixVisual(70, 150, 50, sim)
    particle_slider = Slider(30, 420, 240, MIN_PARTICLES, MAX_NUM_PARTICLES, DEFAULT_NUM_PARTICLES, "Particles")
    randomize_button = Button(30, 460, 240, 40, "Randomize Matrix")
    pause_button = Button(30, 515, 115, 40, "Pause")
    reset_button = Button(155, 515, 115, 40, "Reset")
    widgets = [matrix_display, particle_slider, randomize_button, pause_button, reset_button]



    paused = False
    running = True

    while running:
        """the main loop, every time it loops is one frame"""
        for event in pygame.event.get():
            """checking if the person interacted with anything, clicked a button, moved the mouse, closed the window
            each event is given a widget and are in seperate if's, space bar also pauses"""
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    paused = not paused
            if particle_slider.sliderClick(event):
                sim.adjust_particle_count(particle_slider.value)
            if randomize_button.button_clicked(event):
                sim.randomize_matrix()
            if pause_button.button_clicked(event):
                paused = not paused
            if reset_button.button_clicked(event):
                sim.reset()

        """change the text of the paused button once paused to match if it is paused or not"""
        if paused:
            pause_button.text = "Resume"
        else:
            pause_button.text = "Pause"

        if not paused:
            sim.update()

        """drawing all the things now, they have to be done in the correct order, so BG first, then particles, then the panel with widgets"""
        screen.fill(SIM_BG_COLOUR)
        draw_particles(screen, sim)
        draw_panel(screen, fonts, widgets, clock.get_fps())
        pygame.display.flip()


        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()