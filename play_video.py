import pygame

screen = pygame.display.set_mode((256,192))
is_running = True
clock = pygame.time.Clock()
pause = False

f = open("test.esvf", "rb")

nf = 0
while is_running:
	clock.tick(30)

	instructions = 0

	for e in pygame.event.get():
		if e.type == pygame.QUIT:
			is_running = False
			break
		elif e.type == pygame.KEYDOWN:
			if e.key == pygame.K_SPACE:
				pause = not pause
	if pause:
		continue

	data = f.read(2)
	while data != b"\0\0":
		instructions += 1

		color = (data[0]>>6)*255//3
		color = 0x010101*color

		x = data[0] & 0b00111111
		y = data[1] & 0b00111111
		w = 1
		h = 1

		if data[1] & 0b10000000 != 0:
			w = ord(f.read(1))
		if data[1] & 0b01000000 != 0:
			h = ord(f.read(1))

		screen.fill(color, ((x*4,y*4), (w*4,h*4)))

		data = f.read(2)
	pygame.display.flip()
	nf += 1
	print(f"frame {nf} done in {instructions} instructions")
	pygame.display.set_caption(f"{nf}")

f.close()