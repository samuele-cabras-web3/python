import pygame

original_img = pygame.image.load("./ship.png").convert_alpha()

class Player(pygame.sprite.Sprite):
    def __init__(self, x: float, y: float,  *groups):
        super().__init__(*groups)
        # player vars that's gonna update everytime
        self.pos = pygame.Vector2(
            (x,y)
        ) # center of the screen point type in a tuple
        self.dir = pygame.Vector2(
            0,0
        ) # no tuple because it's stores direction

        self.speed = 500 # pixels for second
        self.width = 180
        self.height = 180
        self.radius = 90

        self.original_image = original_img
        self.original_image = pygame.transform.scale(self.original_image, (self.width, self.height))

        self.original_head_dir = pygame.Vector2(
            0, -1
        ) # no tuple because it's stores direction
        # self.image = pygame.transform.rotate(self.image, 90)

        self.image = self.original_image
        
        self.rect = self.image.get_rect(center=self.pos) # reference

    def update(self, dt: float, keys: pygame.key.ScancodeWrapper, screen_rect: pygame.Rect, *args, **kwargs):
    # reset the direction
        self.dir.x, self.dir.y = 0, 0

        if keys[pygame.K_LEFT]:
            self.dir.x =  -1
        if keys[pygame.K_RIGHT]:
            self.dir.x = 1
        if keys[pygame.K_UP]:
            self.dir.y = -1
        if keys[pygame.K_DOWN]:
            self.dir.y = 1

        if self.dir.magnitude_squared() > 0: 
            self.dir = self.dir.normalize() # unitless

            angle = self.dir.angle_to(self.original_head_dir) # as degrees

            self.image = pygame.transform.rotate(self.original_image, angle)

            self.rect = self.image.get_rect()

        self.pos += self.speed * self.dir * dt

        self.rect.center = (
            self.pos.x,
            self.pos.y
        ) # change position of center of rect

        # doesn't allow to go outside of boundary rect passed
        self.rect.clamp_ip(
            screen_rect
        )

        self.pos.update(
            self.rect.center
        )
        return super().update(*args, **kwargs)