import asyncio
import pygame
import math

cell_size = 5

grid_x_count = 70
grid_y_count = 50

grid = []
selected_x = 0
selected_y = 0

for y in range(grid_y_count):
	grid.append([])
	for x in range(grid_x_count):
		grid[y].append(False)


def update():
	global selected_x
	global selected_y

	mouse_x, mouse_y = pygame.mouse.get_pos()
	selected_x = min(math.floor(mouse_x / cell_size), grid_x_count - 1)
	selected_y = min(math.floor(mouse_y / cell_size), grid_y_count - 1)

	if pygame.mouse.get_pressed()[0]:
		grid[selected_y][selected_x] = True
	elif pygame.mouse.get_pressed()[2]:
		grid[selected_y][selected_x] = False


def on_key_down():
	global grid

	next_grid = []

	for y in range(grid_y_count):
		next_grid.append([])
		for x in range(grid_x_count):
			neighbor_count = 0

			for dy in range(-1, 2):
				for dx in range(-1, 2):
					if (not (dy == 0 and dx == 0) and 0 <=
					    (y + dy) < grid_y_count and 0 <=
					    (x + dx) < grid_x_count and grid[y + dy][x + dx]):

						neighbor_count += 1

			next_grid[y].append(neighbor_count == 3 or
			                    (grid[y][x] and neighbor_count == 2))

	grid = next_grid


def draw(screen):
	screen.fill((0, 0, 0))

	for y in range(grid_y_count):
		for x in range(grid_x_count):
			cell_draw_size = cell_size - 1

			if x == selected_x and y == selected_y:
				color = (67, 67, 67)
			elif grid[y][x]:
				color = (255, 255, 255)
			else:
				color = (10, 10, 10)

			pygame.draw.rect(
			    screen,
			    color,
			    (x * cell_size, y * cell_size, cell_draw_size, cell_draw_size),
			)


async def main():
	pygame.init()
	screen = pygame.display.set_mode(
	    (grid_x_count * cell_size, grid_y_count * cell_size))

	while True:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				pygame.quit()
				return
			if event.type == pygame.KEYDOWN:
				on_key_down()

		update()
		draw(screen)
		pygame.display.update()
		await asyncio.sleep(0)


asyncio.run(main())
