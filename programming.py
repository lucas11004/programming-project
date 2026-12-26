import pygame,os,math,time
from classes import *
from buttons import *
pygame.init()

#this chooses the monitor for the game
os.environ['SDL_VIDEOCENTERED'] = "1"

screen_width = 1440
screen_height = 810

screen = pygame.display.set_mode((screen_width,screen_height))
game_display = pygame.display.set_mode((screen_width,screen_height))
#load buttons
play_img = pygame.image.load('images/play-button.png')
playalt_img = pygame.image.load('images/play-button-alt.png')
lead_img = pygame.image.load('images/leaderboard-button.png')
leadalt_img = pygame.image.load('images/leaderboard-button-alt.png')
exit_img = pygame.image.load('images/exit button.png')
exit_img = pygame.transform.scale(exit_img,(139,66))
exitalt_img = pygame.image.load('images/exit-button-alt.png')
exitalt_img = pygame.transform.scale(exitalt_img,(139,66))
map_img = pygame.image.load('images/map.png')
map_img = pygame.transform.scale(map_img,(1440,810))

#create button instance
play_button = Button(600,410,play_img,playalt_img)
lead_button = Button(10,760,lead_img,leadalt_img)
exit_button = Button(1290,10,exit_img,exitalt_img)
#this will create the screen that the game will run on


timer = 0
leaderboard = []
clock = pygame.time.Clock()
back = pygame.image.load("images/background.png")
back = pygame.transform.scale(back,(1440,810))

def load_leaderboard():
    global leaderboard
    
    try:
        with open("leaderboard.txt","r") as leaders:
            leaderboard = []
            for line in leaders:
                leaderboard.append(line.strip())
        leaders.close()
    except IOError:
        print("No leaderboard available.")
    except ValueError:
        print("File. error. No leaderboard was loaded.")

#creates a contiunous game running loop
def mainmenu():
    global timer
    running = True
    while running:
        screen.blit(back,(0,0))
        if play_button.draw(screen):
            play()
        if lead_button.draw(screen):
            '''screen.fill((0,0,0))
            load_leaderboard()

            paragraph = 200
            for leader in leaderboard:
                screen.blit(300,paragraph,20) 
                """fix later"""
                paragraph += 50
            pygame.display.flip()
            time.sleep(2)
            '''

        if exit_button.draw(screen):
            running = False
         #this is for closing the game
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        pygame.display.update()
        clock.tick(60)/1000
        timer += (1/60)/1000

def play():
    global height
    global width
    global player
    running = True

    Player = player(100,240,512,400)

    Zombie1 = zombie("easy", 200, 200)
    Zombie2 = zombie("medium", 800, 300)
    Zombie3 = zombie("hard", 1100, 600)

    Zombies = [Zombie1, Zombie2, Zombie3]

    wall1 = map(400, 300)
    wall2 = map(430, 300)
    wall3 = map(460, 300)

    while running:
        screen.blit(map_img,(0,0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        # Check keyboard input and calculates movement in pixels per second 
        keys = pygame.key.get_pressed()

        dx = 0
        dy = 0

        dt = clock.tick(60) / 1000

        if keys[pygame.K_w]:
            dy = -Player.speed * dt

        if keys[pygame.K_s]:
            dy = Player.speed * dt

        if keys[pygame.K_a]:
            dx = -Player.speed * dt

        if keys[pygame.K_d]:
            dx = Player.speed * dt

        # Prevents faster diagonal movement
        movement = pygame.math.Vector2(dx, dy)

        if movement.length() > 0:
            movement = movement.normalize()

        dx = movement.x * Player.speed * dt
        dy = movement.y * Player.speed * dt


        Player.move(dx, dy)

        # Move zombies towards player
        Zombie1.moveZombie(Player, dt)
        Zombie2.moveZombie(Player, dt)
        Zombie3.moveZombie(Player, dt)

        # Draw player
        Player.draw(screen)

        # Draw zombies
        Zombie1.draw(screen)
        Zombie2.draw(screen)
        Zombie3.draw(screen)

        # Check zombie collisions
        for Zombie in Zombies:

            if Player.rect.colliderect(Zombie.rect):

                Player.take_damage(1)
        if Player.lives <= 0:

            print("Game Over!") #temporary until i create a game over screen

            running = False

        # Draw player
        Player.draw(screen)
        Player.draw_health(screen)
        # Draw walls
        for wall in walls:
            wall.draw(screen)
        pygame.display.update()
        
        

mainmenu()
