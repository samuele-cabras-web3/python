from preprocess import pygame, screen, screen_rect, clock
from actors import Player

# Global variables
running = True
fps = 60 # frames for second
dt = 0 # frames speed

player = Player(screen.get_width() / 2, screen.get_height() / 2)

while running:
    # Let's Listen Global Window Events
    for event in pygame.event.get():
        # window x is clicked
        if event.type == pygame.QUIT:
            running = False

    screen.fill("blue")

    # Game code start

    # draw the player_surface on sreen like sticky notes
    screen.blit(
        player.image, player.rect
    )

    # Normal keyboard click events
    keys = pygame.key.get_pressed()

    player.update(dt, keys, screen_rect)
    
    if keys[pygame.K_ESCAPE]:
        running = False

    #Game code end

    pygame.display.flip()
    dt = clock.tick(fps) / 1000 # tempo trascorso in quel frame in secinds

pygame.quit()