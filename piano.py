import pygame
import sys

# Initialize Pygame
pygame.init()

# Set up the display
width, height = 800, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Piano")

# Load sound filess
sounds = {
    'a': pygame.mixer.Sound('C4.mp3'),
    's': pygame.mixer.Sound('D4.mp3'),
    'd': pygame.mixer.Sound('E4.mp3'),
    'f': pygame.mixer.Sound('F4.mp3'),
    'g': pygame.mixer.Sound('G4.mp3'),
    'h': pygame.mixer.Sound('A4.mp3'),
    'j': pygame.mixer.Sound('B4.mp3'),
}

# Define colors
white = (255, 255, 255)
black = (0, 0, 0)
pressed_color = (200, 200, 200)  # Color when key is pressed

# Key positions
key_positions = {
    'a': (0, 0),
    's': (1, 0),
    'd': (2, 0),
    'f': (3, 0),
    'g': (4, 0),
    'h': (5, 0),
    'j': (6, 0),
}

# Draw piano keys
def draw_keys(pressed_key=None):
    for key, (x, y) in key_positions.items():
        color = pressed_color if key == pressed_key else white
        pygame.draw.rect(screen, color, (x * 100, y, 100, height))
        pygame.draw.line(screen, black, (x * 100, y), (x * 100, height), 2)
        # Draw the key label
        font = pygame.font.Font(None, 74)
        text = font.render(key.upper(), True, black)
        screen.blit(text, (x * 100 + 35, height // 2 - 50))

# Main loop
while True:
    pressed_key = None  # Track which key is pressed
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                sounds['a'].play()
                pressed_key = 'a'
            elif event.key == pygame.K_s:
                sounds['s'].play()
                pressed_key = 's'
            elif event.key == pygame.K_d:
                sounds['d'].play()
                pressed_key = 'd'
            elif event.key == pygame.K_f:
                sounds['f'].play()
                pressed_key = 'f'
            elif event.key == pygame.K_g:
                sounds['g'].play()
                pressed_key = 'g'
            elif event.key == pygame.K_h:
                sounds['h'].play()
                pressed_key = 'h'
            elif event.key == pygame.K_j:
                sounds['j'].play()
                pressed_key = 'j'

    # Draw the keys
    screen.fill(black)
    draw_keys(pressed_key)
    pygame.display.flip()

    # Reset pressed key after drawing
    if pressed_key:
        pygame.time.delay(100)  # Delay to show the pressed key effect