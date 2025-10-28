import pygame
import random


rocket_png = pygame.transform.scale(pygame.image.load("rockey.png"), (75, 25))
boss_png = pygame.transform.scale(pygame.image.load("bossy.png"), (85,100))
laser_png = pygame.transform.scale(pygame.image.load("penny.png"), (240, 220))

class Boss:
	def __init__(self, position, display, player):
		self.position = position
		self.display  = display
		self.player   = player

		self.laser_list  = []
		self.laser_delay = 100

		self.rocket_left = []
		self.rocket_right = []
		self.rocket_delay = 1500
		#self.rockets_left: []

		self.attacks = ["Lasers", "Lasers", "Lasers", "Rockets"]
		self.attack = ""
		self.time_left = 0

		self.damaging_rects = [] # every rect that will damage the player, goes in here.

	def get_rect(self):
		return pygame.Rect(self.position.x, self.position.y, 85, 100)
	
	def rockets(self):
		
		if self.rocket_delay % 85 == 1 and self.time_left > 600:
			random_int = random.randint(1,2)
			if random_int == 1:
				self.rocket_right.append(pygame.Rect(-100, random.randint(500, 790), 75, 15))
			else:
				self.rocket_left.append(pygame.Rect(2000, random.randint(500, 790), 75, 15))

		self.rocket_delay -= 1


	def lasers(self):
		if len(self.laser_list) == 0: # if the length of the list equals 0
			for i in range(random.randint(25, 75)):	   # repeat 10 times
				self.laser_list.append(pygame.Rect(random.randint(-10, 1900), self.position.y-25, 240, 50)) # adds the rect value to the list

		self.laser_delay -= 1
		if self.laser_delay > 0:
			return
		
		print(len(self.laser_list))
		
		if self.laser_delay <= 0:
			for laser in self.laser_list:
				self.damaging_rects.append(pygame.Rect(laser.centerx-5, laser.y+50, 5, 1000))	



	def update(self):

		self.damaging_rects = [] # previously we wouldnt clear this list untill the attack was finished.
		# some attacks stop showing but are still running seconds after.
		# Since the attacks already had a system to continue appending new rects to the damaging rects list we can just clear it
		# after we clear the list all the items that should be appended get appended back in.
		# this doesn't only help with hitbox's but keeps the list short, before it would stack up into the thousands now it stays below 100 at all times.
		#pygame.draw.rect(self.display, (255, 0, 0), self.get_rect())
		self.display.blit(boss_png, self.get_rect())

		self.time_left -= 1
		if self.time_left <= -100:

			self.laser_list  = []
			self.damaging_rects = []
			self.laser_delay = 100

			self.rocket_delay = 1500
			
			self.attack = random.choice(self.attacks)
			if self.attack == "Lasers":
				self.time_left = 300
			elif self.attack == "Rockets":
				self.rocket_right.append(pygame.Rect(-100, random.randint(720, 790), 75, 15))
				self.time_left = 2000

		if self.attack == "Lasers" and self.time_left > 1:
			self.lasers()

			for damaging_rect in self.damaging_rects:
				pygame.draw.rect(self.display, (255, 0, 0), damaging_rect)
							
			for laser in self.laser_list:
				#pygame.draw.rect(self.display, (255, 100, 25), laser)
				self.display.blit(laser_png, laser)

		if (self.attack == "Rockets" and self.time_left > 1) or (len(self.rocket_left) + len(self.rocket_right)) >= 1:
			self.rockets()

			for rocket in self.rocket_left:
				rocket.x -= 2
				if rocket.x < -100:
					self.rocket_left.remove(rocket)
					#self.damaging_rects.remove(rocket) # The damage rects would stack up to 15,000 before being deleted
				#pygame.draw.rect(self.display, (255, 25, 25), rocket)
				self.display.blit(pygame.transform.flip(rocket_png, 1,0), rocket)
				self.damaging_rects.append(rocket)

			for rocket in self.rocket_right:
				rocket.x += 2 
				if rocket.x > 2100:
					self.rocket_right.remove(rocket)
					#self.damaging_rects.remove(rocket) # The damage rects would stack up to 15,000 before being deleted
				#pygame.draw.rect(self.display, (255, 25, 25), rocket)
				self.display.blit(rocket_png, rocket)
				self.damaging_rects.append(rocket)