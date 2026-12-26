from tkinter import font

import pygame
import math
import random

walls = []

class body:
    def __init__(self,myxpos,myypos,mycol,mysurf):
        self.xposition = myxpos
        self.yposition = myypos
        self.colour = mycol
        self.surface = mysurf
        
    def setxpos(xposition):
        xposition = 0
        
    def setypos(yposition):
        yposition = 0

    def getxpos(xposition):
            return xposition

    def getypos(yposition):
        return yposition

    def changecolour(newcol):
        colour = newcol

    def updatepos(newx,newy):
        xposition = newx
        yposition = newy #I will have to run body.draw() after this each time when it is animated
    
    #initialises the body object
    def draw(self):
        pygame.draw.rect(self.surface,self.colour,[self.xposition,self.yposition])
        #draws the body as a circle on the given surface with a specific colour



class human:
    def __init__(self,myhealth,myspeed):
        self.health = myhealth
        self.speed = myspeed
#defines the human class for my player and zombies

    def get_health(self):
        return self.health

    def set_health(self, newhealth):
        self.health = newhealth
    #this health can be adjusted for the zombies

class player(human):

    def __init__(self, myhealth, myspeed, x, y):
        super().__init__(myhealth, myspeed)
        self.last_damage = 0
        self.damage_cooldown = 500

        # Floating-point coordinates
        self.x = float(x)
        self.y = float(y)

        # Player collision rectangle
        self.rect = pygame.Rect(x, y, 30, 30)

        self.lives = 3

    def move(self, dx, dy):

        # Move horizontally first
        if dx != 0:
            self.move_single_axis(dx, 0)

        # Move vertically second
        if dy != 0:
            self.move_single_axis(0, dy)

    def move_single_axis(self, dx, dy):

        # Update precise coordinates
        self.x += dx
        self.y += dy

        # Update collision rectangle
        self.rect.x = round(self.x)
        self.rect.y = round(self.y)

        # Check collision with walls
        for wall in walls:

            if self.rect.colliderect(wall.rect):

                if dx > 0:
                    self.rect.right = wall.rect.left

                if dx < 0:
                    self.rect.left = wall.rect.right

                if dy > 0:
                    self.rect.bottom = wall.rect.top

                if dy < 0:
                    self.rect.top = wall.rect.bottom

                # Synchronise floating-point coordinates
                self.x = float(self.rect.x)
                self.y = float(self.rect.y)

        # Prevent player leaving screen
        self.rect.clamp_ip(pygame.Rect(0, 0, 1440, 810))

        # Synchronise coordinates again
        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

    def take_damage(self, damage):

        current_time = pygame.time.get_ticks()

        if current_time - self.last_damage >= self.damage_cooldown:

            self.lives -= damage

            self.last_damage = current_time

            if self.lives < 0:
                self.lives = 0

    def draw_health(self, screen):

        font = pygame.font.SysFont("Arial", 30)

        health_text = font.render("Lives: " + str(self.lives),True,(255, 255, 255))

        screen.blit(health_text, (80, 20))

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 0, 0), self.rect)


class map:

    def __init__(self, wx, wy):
        self.rect = pygame.Rect(wx, wy, 30, 30)
        walls.append(self)

    def draw(self, screen):
        pygame.draw.rect(screen, (100, 100, 100), self.rect)

#This provides the 3 lives system using a variable that can be changed in the main program

class zombie(human):
    def __init__(self, difficulty, x, y):

        # Set zombie difficulty
        if difficulty == "easy":
            health = 80
            speed = 100

        elif difficulty == "hard":
            health = 120
            speed = 210

        else:
            health = 100
            speed = 150

        super().__init__(health, speed)

        # Starting position
        self.x = float(x)
        self.y = float(y)

        self.rect = pygame.Rect(x, y, 30, 30)

    def moveZombie(self, Player, dt):

        # Calculate direction towards player
        dirvect = pygame.math.Vector2(
            Player.x - self.x,
            Player.y - self.y
        )

        # Prevent division by zero
        if dirvect.length() > 0:

            # Normalise direction
            dirvect = dirvect.normalize()

            # Calculate movement
            dx = dirvect.x * self.speed * dt
            dy = dirvect.y * self.speed * dt

            # Use existing collision system
            self.move(dx, dy)

    def move(self, dx, dy):

        # Horizontal movement
        if dx != 0:
            self.move_single_axis(dx, 0)

        # Vertical movement
        if dy != 0:
            self.move_single_axis(0, dy)

    def move_single_axis(self, dx, dy):

        self.x += dx
        self.y += dy

        self.rect.x = round(self.x)
        self.rect.y = round(self.y)

        # Check wall collisions
        for wall in walls:

            if self.rect.colliderect(wall.rect):

                if dx > 0:
                    self.rect.right = wall.rect.left

                if dx < 0:
                    self.rect.left = wall.rect.right

                if dy > 0:
                    self.rect.bottom = wall.rect.top

                if dy < 0:
                    self.rect.top = wall.rect.bottom

                self.x = float(self.rect.x)
                self.y = float(self.rect.y)

        # Keep zombie inside the screen
        self.rect.clamp_ip(pygame.Rect(0, 0, 1440, 810))

        self.x = float(self.rect.x)
        self.y = float(self.rect.y)

        self.last_damage = 0
        self.damage_cooldown = 1000
        def take_damage(self, damage):

            current_time = pygame.time.get_ticks()

            if current_time - self.last_damage >= self.damage_cooldown:

                self.health -= damage

            self.last_damage = current_time

            if self.health < 0:
                self.health = 0


    def draw(self, screen):
        pygame.draw.rect(screen, (0, 150, 0), self.rect)


class items(body):
    def __init__(self,mybandage,mymedkit):
        self.bandage = mybandage
        self.medkit = mymedkit
#defines how the health items will work and how much health they give to the player

    def get_bandage(bandage):
        return bandage

    def set_bandage(lives):
        if lives < 3:
            return lives + 0.5
        

class weapons(items):
    def __init__(self,myfiresound,myammo):
     self.firesound = myfiresound
     self.ammo = myammo
#this defines the firesound and the ammo the user has

    def shoot(self,Screen_Width):
        
        if ammo > 0:
            for event in pygame.event.get():
              #  if event.type == pygame.KEYDOWN and Gun.image == NOGUN: 
               #     if event.key == pygame.K_SPACE and Gun.image == NOGUN: 
        #Initialize Bullet so it's not null 
                        Bullet.rect.center = self.rect.center 
        if self.direction == 0: 
            Bullet.direction = 0 

        if Bullet != "":
         Bullet.X += 10 
        if Bullet.X > Screen_Width() :
         Bullet = ""

        pygame.mixer.Sound("myfiresound")
        pygame.mixer.music.stop()
        ammo += -1

    #this will play the sound associates with firing and remove 1 bullet from the user's total

