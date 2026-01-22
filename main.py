import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot



def main():

    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
   

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (updatable, drawable, shots)


    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_end = False
    player = Player(SCREEN_WIDTH//2, SCREEN_HEIGHT//2, PLAYER_RADIUS)
    asteroid_field = AsteroidField()

    
    while game_end == False:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        screen.fill("black")
            
        dt = clock.tick(60) / 1000

        for obj in updatable:
            obj.update(dt)
                    
        for obj in drawable:   
            obj.draw(screen)
        
        for obj in asteroids:
            if obj.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for obj in asteroids:
            for shot in shots:
                if shot.collides_with(obj):
                    log_event("asteroid_shot")
                    shot.kill()
                    obj.split()

        

        pygame.display.flip()         
        
        
   
if __name__ == "__main__":
    main()
