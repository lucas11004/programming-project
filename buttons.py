import pygame
import time

#button class
class Button():
	def __init__(self,x,y,image):
		self.image = image
		#self.altimage = altimage
		self.rect = self.image.get_rect()
		self.rect.topleft = (x,y)
		self.clicked = False
		
	def draw(self, surface):
		action = False
		#get mouse position
		pos = pygame.mouse.get_pos() 
		
		#check mousover and clicked conditions
		if self.rect.collidepoint(pos):
			if pygame.mouse.get_pressed()[0] ==1:
				self.clicked = True
				action = True
		surface.blit(self.image, (self.rect.x, self.rect.y))
		if pygame.mouse.get_pressed()[0] == 0:
			self.clicked = False
				#draw button on screen
		surface.blit(self.image, (self.rect.x, self.rect.y))
		return action


