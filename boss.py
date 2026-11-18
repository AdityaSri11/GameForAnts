
# Code inspired from https://thumby.us/Education/Get-Started/

from thumbySprite import Sprite
import thumbyButton as buttons
from thumbyGraphics import display

import thumby
import random

# shipMap = # BITMAP: width: 13, height: 13

bitmap6 = bytearray([8,4,2,1,1,2,4,14,115,127,191,190,190,191,127,115,14,4,2,1,1,2,4,8])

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

thumby.display.setFPS(30)

dropping = False;

# Health here is a percent of the total health - so 33 would = 33% health for the meter below 
health = 100

while(True):
    thumby.display.fill(0) # Fill canvas to black
    
    thumby.display.drawRectangle(0, 0, thumby.display.width , 6, 1)
    thumby.display.drawFilledRectangle(2, 2, int((68 * health) / 100), 2, 1)
    
    thumby.display.drawSprite(ant1)
    thumby.display.drawSprite(ant2)
    thumby.display.drawSprite(ant3)
    
    if dropping == False:
        
        a = random.randint(0, 5)
        dropping = True
    
    thumby.display.drawSprite(antler_shots[a])
    antler_shots[a].y += 0.5
    
    if antler_shots[a].y > 40:
        dropping = False 
        antler_shots[a].y = 10
    
    thumby.display.update()

