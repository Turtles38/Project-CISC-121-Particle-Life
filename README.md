# Particle Life

**CISC-121 | Queen's University**

## 🎬 Demo Video

https://youtu.be/3fIsZdDkEH0?si=QodiSJxPlmP8vbk2

## Project Description

Particle Life is a Python application that shows how particles interact with each creating complex behaviour. Coloured particles attract and repel each other based
on an attraction matrix, and from those rules they can form a variety of cool shapes and patterns. The problem my program addresses is visualizing complex emergence, 
similar to that of the butterfly effect, where the flap of a butterflys wings can create a tornado, a simple rule set can cascade into emergent complexity.
It is inherintley difficult to understand the complexity of an unpredictable system, which is why my program lets users visualize, interact with and understand the idea.
It shows how changing the rules of the most basic systems creates some of the most interesting and unique systems possible. My program is meant for students or anyone curious
about simulations.

## Screenshots

*Figure 1: Main application interface*

<img width="1000" alt="Application interface" src="ApplicationInterface.png" />


*Figure 2: Example of random system*

<img width="1000" alt="Example of the system" src="ExampleOfSystem.png" />

## Features

- Coloured Particles Attract and Repel Each other
- Attraction Matrix controlling how the particles attract and repel to each other
- Slider to change the number of particles
- Randomization button create a randomized attraction matrix
- Pause/Resume button (or space bar)
- wrap around edges so if particles leave one side they come back from the corresponding other

## Technologies Used

- Python
- Pygame

## Installation and Running the Application

### Prerequisites

- Python 3
- Pygame

### Step 1: Clone the repository

`git clone https://github.com/Turtles38/Project-CISC-121-Particle-Life.git`

### Step 2: Install dependencies

`pip install -r requirements.txt`

### Step 3: Run the application

`python main.py`

## Lessons Learned

While developing this application, I learned how to turn a physics idea I always found intersting into a visual demonstration with easy to interact with and understand widgets
using pygame. I also learned that a program can run with no errors and still be incorrect. In my first launch of my program, all of the particles were on the screen, but none
of them were moving, all because of an identation mistake. Later I was having issues with the border wrapping, it took me quite a while to see that the issue was I accidently
put a dy where a dx should have been, yet the code still ran. I learned that issues like this are hard to debug as they do not alert of an error when ran. Although creating ways 
to test the code such as putting print statements between code to output speeds or positions helped identify issues and I plan to use similar tehcniques in future coding problems
I have.

### Example Test Cases

| Test Case | Expected Result | Initial Result | Final Status |
|---|---|---|---|
| Run the simulation | Particles move and form groups | Nothing moved | Fixed |
| Particles near each other interact | ALl particles move | Only a few were moving | Fixed |
| click randomize matrix | creates new attraction/repulsion rules | Successful | Pass |
| Drag the particle slider | Particles added or removed | Sucessful | Pass |
| Pause and Resume | Particles freeze, button says "Resume", then continue | Successful | Pass |
| Reset | set particles velocites to 0 and randomize positions | Successful | Pass |

## Opportunities

In the future, I would like to extend this application by:

- Optimizing the program more so more particles can be simulated (very laggy at 1000+ particles)
- Let the user change the matrix coefficent values themselves
- Making it so the user can add more than 4 particles
- Add a zooming in/out feature
- Friction Slider

## Wins

I am most proud of seeing my simulation create rings, cells, and groups chasing each other, I even saw a worm like structure in one of my simulations.
I am very happy with the result of my code and I did not think the project to the extent I built it would be possible. I learnt alot of new ways to code
and I am very surprised at how easy it was to use Pygame, I used it as a kid a little bit, and it was nice getting to use it again. In future projects I
plan to make sure clear and nice to interact with widets are present, as they really polish the project.

## About the Developer (Optional)

**Ryan Davis**

Hello! I am Ryan Davis, my program at Queens University is Mathematical Physics, I love both math and physics and I want to learn more computer science
so I can simulate physical systems. That is why I chose particle life, as I have always liked the physical idea so I wanted to put it into practice.

CISC-121 | Queen's University

## Acknowledgements (If Applicable)

Pygame
- https://www.youtube.com/watch?v=8OMghdHP-zs  (I did not watch this entire video, but alot of explanations in the video helped me troubleshoot)
- https://www.youtube.com/watch?v=q_2xwkjefNo  (Was useful for learning to make buttons and also the basics of sliders)
- https://www.youtube.com/watch?v=0Kx4Y9TVMGg  (Was helpful for seeing a similar project, the code was not python, but the ideas helped)
- https://claude.ai/share/2d9b6ba8-f58d-49f6-857c-0f0eb6a8722c  (Used claude for a layout of the project and some formatting issues with the screenshots and readme)