# may the lord have mercy to anyone reading this code

# NOTE: The program assume the video is at 30fps and 4:3
# The video will be slower or faster when played if not at 30fps
# Might be fixed later (if I have the time and motivation)

import cv2
import math

vid = cv2.VideoCapture("ba.mp4")
success, last_frame = vid.read()

# Configs
OUTPUT_RESX = 64
OUTPUT_RESY = 48

f = open("test.esvf", "wb")

# Do not touch.
FLAG_FILLX = 0b10000000
FLAG_FILLY = 0b01000000
INPUT_RESX = int(vid.get(3))
INPUT_RESY = int(vid.get(4))
IO_RATIO_X = INPUT_RESX/OUTPUT_RESX
IO_RATIO_Y = INPUT_RESY/OUTPUT_RESY

def Write(x,y,width,height,color):
	# the last 2 bits of x and y aren't used and can be used for flags and color
	b = bytearray((x,y))
	b[0] += 0b11000000*color

	if width > 1:
		b[1] += FLAG_FILLX
		b.append(width)
	if height > 1:
		b[1] += FLAG_FILLY
		b.append(height)

	f.write(b)

print(IO_RATIO_X)
print(IO_RATIO_Y)

nf = 0
while success:
	success, frame = vid.read()

	diff = []

	for y in range(OUTPUT_RESY):
		l = []
		for x in range(OUTPUT_RESX):
			# holy fuck
			iy = min(INPUT_RESY-1,math.ceil(y*IO_RATIO_Y))
			ix = min(INPUT_RESX-1,math.ceil(x*IO_RATIO_X))

			last_color = int(sum(last_frame[iy][ix]) > 50)
			color = int(sum(frame[iy][ix]) > 50)

			if last_color == color:
				l.append(color+0b10000000)
			else:
				l.append(color)
		diff.append(l)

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

			Write(x,y,dx,dy, color)
	f.write(b"\0\0")

	if nf%100 == 0:
		print(f"Frame {nf} done")

	last_frame = frame
	nf += 1