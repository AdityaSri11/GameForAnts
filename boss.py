
# Code inspired from https://thumby.us/Education/Get-Started/

from thumbySprite import Sprite
import thumbyButton as buttons
from thumbyGraphics import display

import thumby
import random

# shipMap = # BITMAP: width: 13, height: 13

bitmap6 = bytearray([8,4,2,1,1,2,4,14,115,127,191,190,190,191,127,115,14,4,2,1,1,2,4,8])

# BITMAP: width: 4, height: 4
# BITMAP: width: 4, height: 4
bitmap3 = bytearray([9,6,6,9])

ant1 = thumby.Sprite(24, 8, bitmap6, key=0)
ant1.x = 0 
ant1.y = 7

ant2 = thumby.Sprite(24, 8, bitmap6, key=0)
ant2.x = 24 
ant2.y = 7

ant3 = thumby.Sprite(24, 8, bitmap6, key=0)
ant3.x = 48 
ant3.y = 7

bitmap0 = bytearray([3])

antler_shots = []
for _ in range(6):
    antler_shots.append(thumby.Sprite(1,2,bitmap0))

x_s = [0,24,24,48,48,71]

for a in range(len(antler_shots)):
    antler_shots[a].x = x_s[a]
    antler_shots[a].y = 10
    
mouth_shots = []
for _ in range(3):
    mouth_shots.append(thumby.Sprite(4,4,bitmap3))

x_s = [10, 34, 58]

for m in range(len(mouth_shots)):
    mouth_shots[m].x = x_s[m]
    mouth_shots[m].y = 14

thumby.display.setFPS(30)

dropping = False;

# Health here is a percent of the total health - so 33 would = 33% health for the meter below 
health = 100

while(True):
    thumby.display.fill(0) # Fill canvas to black
    
    # Healthbar 
    thumby.display.drawRectangle(0, 0, thumby.display.width , 6, 1)
    thumby.display.drawFilledRectangle(2, 2, int((68 * health) / 100), 2, 1)
    
    thumby.display.drawSprite(ant1)
    thumby.display.drawSprite(ant2)
    thumby.display.drawSprite(ant3)
    
    if dropping == False:
        
        a = random.randint(0, 5)
        c = random.randint(0, 5)
        
        while (a == c):
            a = random.randint(0, 5)
            c = random.randint(0, 5)
        
        b = random.randint(0, 2)
        dropping = True
    
    thumby.display.drawSprite(antler_shots[a])# BITMAP: width: 5, height: 5
    thumby.display.drawSprite(antler_shots[c])
    thumby.display.drawSprite(mouth_shots[b])

    antler_shots[a].y += 0.5
    antler_shots[c].y += 0.5
    mouth_shots[b].y += 1
    
    if antler_shots[a].y > 40:
        dropping = False 
        antler_shots[a].y = 10
        antler_shots[c].y = 10
        mouth_shots[b].y = 14
        
    
    thumby.display.update()

