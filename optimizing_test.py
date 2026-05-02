import pygame, random, math

screen = pygame.display.set_mode((525,525))
is_running = True

"""frame1 = [
[1, 0, 0, 1, 1, 1, 0, 1, 1, 0], 
[1, 1, 0, 0, 0, 0, 0, 0, 1, 1], 
[1, 1, 1, 1, 0, 0, 0, 0, 0, 1], 
[0, 1, 1, 0, 0, 1, 0, 0, 0, 1], 
[0, 0, 0, 1, 0, 1, 1, 1, 0, 1], 
[1, 0, 1, 0, 0, 1, 1, 0, 0, 0], 
[1, 1, 1, 1, 0, 1, 0, 0, 1, 0], 
[0, 1, 0, 1, 0, 0, 1, 0, 0, 0], 
[0, 0, 0, 0, 0, 1, 0, 1, 0, 0], 
[0, 1, 0, 1, 1, 1, 1, 0, 1, 0]]

frame2 = [
[1, 0, 0, 0, 1, 0, 0, 0, 1, 0], 
[1, 1, 0, 1, 0, 0, 1, 1, 1, 0], 
[0, 0, 1, 0, 0, 0, 1, 1, 1, 1], 
[0, 1, 1, 1, 0, 1, 1, 0, 0, 0], 
[0, 0, 0, 0, 1, 1, 0, 1, 1, 1], 
[0, 0, 0, 0, 1, 0, 1, 0, 0, 0], 
[0, 1, 0, 0, 1, 1, 0, 1, 1, 0], 
[0, 0, 1, 0, 1, 0, 1, 0, 1, 1], 
[1, 0, 0, 1, 0, 1, 1, 1, 0, 1], 
[0, 1, 1, 1, 0, 0, 0, 0, 0, 0]]"""

frame1 = None
frame2 = None
diff = []
result = []

def DisplayBuffer(offx,offy, buffer):
	for y in range(len(buffer)):
		for x in range(len(buffer[y])):
			screen.fill(0xFFFFFF*buffer[y][x], ((offx+x*10,offy+y*10),(10,10)))

def FillDiff(x,y, w,h, color):
	screen.fill(0xFF0000, ((x*10, 275+y*10),(10*w,10*h)))
	pygame.draw.rect(screen, 0xFFFFFF*color, ((x*10+2,277+y*10), (10*w-4, 10*h-4)), 2)

	screen.fill(0xFFFFFF*color, ((275+x*10, 275+y*10),(10*w,10*h)))

def Test():
	frame1 = [[random.randint(0,1) for i in range(25)] for j in range(25)]
	frame2 = [[random.randint(0,1) for i in range(25)] for j in range(25)]

	diff = []

	for y in range(25):
		l = []
		for x in range(25):
			last_color = frame1[y][x]
			color = frame2[y][x]

			if last_color == color:
				l.append(color+0b10000000)
			else:
				l.append(color)
		diff.append(l)
	n_instruction = 0

	DisplayBuffer(0,0, frame1)
	DisplayBuffer(0,275, frame1)
	DisplayBuffer(275,275, frame1)
	DisplayBuffer(275,0, frame2)

	for y in range(len(frame1)):
		for x in range(len(frame1)):
			if frame2[y][x] == frame1[y][x]:
				diff[y][x] += 2

	last_color = None
	for y in range(len(diff)):
		for x in range(len(diff[y])):
			if diff[y][x]&0b10000000 != 0:
				continue

			color = diff[y][x]
			dx = 0
			while x+dx < len(diff[y]) and (diff[y][x+dx]&0b01111111) == color:
				diff[y][x+dx] = (diff[y][x+dx]&0b01111111)+0b10000000
				dx += 1

			dy = 1
			while y+dy < len(diff):
				idk = True
				for i in range(dx):
					if diff[y+dy][x+i] != color and (diff[y+dy][x+i]&0b01111111) != color:
						idk = False
						break
				if not idk:
					break

				for i in range(dx):
					diff[y+dy][x+i] = (diff[y+dy][x+i]&0b01111111)+0b10000000
				dy += 1

			FillDiff(x,y,dx,dy, color)
			n_instruction += 1

	print(n_instruction)

Test()
while is_running:
	screen.fill(0x888888, ((250,0),(25,525)))
	screen.fill(0x888888, ((0,250),(525,25)))
	pygame.display.flip()

	for e in pygame.event.get():
		if e.type == pygame.QUIT:
			is_running = False
			break

		if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
			Test()
			pygame.display.flip()