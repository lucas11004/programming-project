import pygame
import time

#button class
class Button():
	def __init__(self,x,y,image):
		self.image = image
		self.rect = self.image.get_rect()
		self.rect.topleft = (x,y)
		
	def draw(self, surface):

		#get mouse position
		pos = pygame.mouse.get_pos()
		
		#check mousover and clicked conditions
		if self.rect.collidepoint(pos):
			if pygame.mouse.get_pressed()[0] ==1:
				print('click')
				#draw button on screen
		surface.blit(self.image, (self.rect.x, self.rect.y))


