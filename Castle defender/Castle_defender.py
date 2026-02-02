import pygame
import math
import random
from enemy import Enemy
from button import Button


pygame.init()


screen_width = 800 
screen_height = 600

white = (255, 255, 255)

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Castle Defender')

clock = pygame.time.Clock()
fps = 60

level = 1
level_difficulty = 0
target_difficulty = 1000
difficulty_multiplier = 1.1
game_over = False
next_level = False
enemy_timer = 1000
last_enemy = pygame.time.get_ticks()
enemies_alive = 0
high_score = 0


font = pygame.font.SysFont('Futura', 30)
font_60 = pygame.font.SysFont('Futura', 60)


white = (255, 255, 255)
grey = (100, 100, 100)

bg = pygame.image.load('img/bg.png').convert_alpha()

castle_img_100 = pygame.image.load('img/castle/castle_100.png').convert_alpha()
castle_img_50 = pygame.image.load('img/castle/castle_50.png').convert_alpha()
castle_img_25 = pygame.image.load('img/castle/castle_25.png').convert_alpha()

fireball_img = pygame.image.load('img/fireball.png').convert_alpha()
f_w = fireball_img.get_width()
f_h = fireball_img.get_height()
fireball_img = pygame.transform.scale(fireball_img, (int(f_w * 0.5), int(f_h * 0.5)))

enemy_animations = []
enemy_types = ['goblin', 'goblin_red', 'goblin_purple']
enemy_health = [75, 125, 200]


animation_types = ['walk', 'attack', 'death']
for enemy in enemy_types:

	animation_list = []
	for animation in animation_types:

		temp_list = []

		num_of_frames = 6
		for i in range(num_of_frames):
			img = pygame.image.load(f'img/enemies/{enemy}/{animation}/{i}.png').convert_alpha()
			e_w = img.get_width()
			e_h = img.get_height()
			img = pygame.transform.scale(img, (int(e_w * 1.2), int(e_h * 1.2)))
			temp_list.append(img)
		animation_list.append(temp_list)
	enemy_animations.append(animation_list)


repair_img = pygame.image.load('img/repair.png').convert_alpha()

armour_img = pygame.image.load('img/armour.png').convert_alpha()


def draw_text(text, font, text_col, x, y):
	img = font.render(text, True, text_col)
	screen.blit(img, (x, y))

def show_info():
	draw_text('Money: ' + str(castle.money), font, grey, 10, 10)
	draw_text('Score: ' + str(castle.score), font, grey, 180, 10)
	draw_text('High Score: ' + str(high_score), font, grey, 180, 30)
	draw_text('Level: ' + str(level), font, grey, screen_width // 2, 10)
	draw_text('Health: ' + str(castle.health) + " / " + str(castle.max_health), font, grey, screen_width - 230, screen_height - 50)


class Castle():
	def __init__(self, image100, image50, image25, x, y, scale):
		self.health = 1000
		self.max_health = self.health
		self.fired = False
		self.money = 0
		self.score = 0

		width = image100.get_width()
		height = image100.get_height()

		self.image100 = pygame.transform.scale(image100, (int(width * scale), int(height * scale)))
		self.image50 = pygame.transform.scale(image50, (int(width * scale), int(height * scale)))
		self.image25 = pygame.transform.scale(image25, (int(width * scale), int(height * scale)))

		self.rect = self.image100.get_rect()
		self.rect.x = x
		self.rect.y = y


	def shoot(self):
		pos = pygame.mouse.get_pos()
		x_dist = pos[0] - self.rect.midleft[0] - 50 
		y_dist = -(pos[1] - self.rect.midleft[1])
		self.angle = math.degrees(math.atan2(y_dist, x_dist))

		if pygame.mouse.get_pressed()[0] and self.fired == False:
			self.fired = True
			fireball = Fireball(fireball_img, self.rect.midleft[0] + 50, self.rect.midleft[1], self.angle)
			fireball_group.add(fireball)

		if 	pygame.mouse.get_pressed()[0] == False:
			self.fired = False



	def draw(self):

		if self.health <= 250:
			self.image = self.image25
		elif self.health <= 500:
			self.image = self.image50
		else:
			self.image = self.image100		

		screen.blit(self.image, self.rect)



class Fireball(pygame.sprite.Sprite):
	def __init__(self, image, x, y, angle):
		pygame.sprite.Sprite.__init__(self)
		self.image = image
		self.rect = self.image.get_rect()
		self.rect.x = x	
		self.rect.y = y
		self.angle = math.radians(angle)
		self.speed = 10

		self.dx = math.cos(self.angle) * self.speed
		self.dy = -(math.sin(self.angle) * self.speed)

	def update(self):
		
		if self.rect.right < 0 or self.rect.left > screen_width or self.rect.bottom < 0 or self.rect.top > screen_height:
			self.kill()

		self.rect.x += self.dx	
		self.rect.y += self.dy


class Crosshair():
	def __init__(self, scale):
		image = pygame.image.load('img/crosshair.png').convert_alpha()
		width = image.get_width()
		height = image.get_height()

		self.image = pygame.transform.scale(image, (int(width * scale), int(height * scale)))
		self.rect = self.image.get_rect()

		pygame.mouse.set_visible(False)

	def draw(self):
		mx, my = pygame.mouse.get_pos()
		self.rect.center = (mx, my)
		screen.blit(self.image, self.rect)	


castle = Castle(castle_img_100, castle_img_50, castle_img_25, screen_width - 150, screen_height - 350, 1.2)	

crosshair = Crosshair(0.5)

repair_button = Button(screen_width - 220, 10, repair_img, 0.06)
armour_button = Button(screen_width - 105, 10, armour_img, 0.06)

fireball_group = pygame.sprite.Group()
enemy_group = pygame.sprite.Group()



run = True
while run:

	clock.tick(fps)

	screen.blit(bg, (0, 0))

	castle.draw()
	castle.shoot()

	crosshair.draw()

	fireball_group.update()
	fireball_group.draw(screen)

	enemy_group.update(screen, castle, fireball_group)

	show_info()

	repair_button.draw(screen)
	armour_button.draw(screen)

	if level_difficulty < target_difficulty:
		if pygame.time.get_ticks() - last_enemy > enemy_timer:

			e = random.randint(0, len(enemy_types) - 1)

			enemy = Enemy(enemy_health[e], enemy_animations[e], -100, screen_height - 100, 1)
			enemy_group.add(enemy)

			last_enemy = pygame.time.get_ticks()

			level_difficulty += enemy_health[e]

	if level_difficulty >= target_difficulty:
		
		enemies_alive = 0
		for e in enemy_group:
			if e.alive == True:
				enemies_alive += 1

		if enemies_alive == 0 and next_level == False:
			next_level = True
			level_reset_time = pygame.time.get_ticks()

	if next_level == True:
		draw_text('LEVEL COMPLETE!!', font_60, white, 200, 300)

		if pygame.time.get_ticks() - level_reset_time > 1500:
			next_level = False
			level += 1
			last_enemy = pygame.time.get_ticks()
			target_difficulty *= difficulty_multiplier
			level_difficulty = 0
			enemy_group.empty()						


	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			run = False

	pygame.display.update()		

pygame.quit()			