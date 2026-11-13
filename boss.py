
# Code inspired from https://thumby.us/Education/Get-Started/

from thumbySprite import Sprite
import thumbyButton as buttons
from thumbyGraphics import display

import thumby

# shipMap = # BITMAP: width: 13, height: 13

bitmap6 = bytearray([8,4,2,1,1,2,4,14,115,127,191,190,190,191,127,115,14,4,2,1,1,2,4,8])

ant1 = thumby.Sprite(24, 8, bitmap6, key=0)
ant1.x = 0 
ant1.y = 2

ant2 = thumby.Sprite(24, 8, bitmap6, key=0)
ant2.x = 25 
ant2.y = 2

ant3 = thumby.Sprite(24, 8, bitmap6, key=0)
ant3.x = 50 
ant3.y = 2

bitmap0 = bytearray([3])

beamSpr = thumby.Sprite(1,2, bitmap0)
beamSpr.x = 25 # place beam so it's hidden at the tip of the ship
beamSpr.y = 4


moveNum = 1

thumby.display.setFPS(30)

while(True):
    thumby.display.fill(0) # Fill canvas to black

    thumby.display.drawSprite(ant1)
    thumby.display.drawSprite(ant2)
    thumby.display.drawSprite(ant3)
    
    thumby.display.drawSprite(beamSpr)
    
    beamSpr.y += 0.5
    
    thumby.display.update()

