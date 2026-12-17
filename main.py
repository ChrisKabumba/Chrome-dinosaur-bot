import pyautogui
import time

for i in range(3, 0, -1):
    print('Start in ' + str(i))
    time.sleep(1)
print('Start')

# Game loop
# In 0.1 sec, locate all obstacles and avoid them

pyautogui.press('space')

while True:
    if pyautogui.pixelMatchesColor(1220, 630, (172, 172, 172), tolerance=5):
        pyautogui.press('space') # most cactus
        print('Up cactus')

    if pyautogui.pixelMatchesColor(1221, 635 , (172, 172, 172), tolerance=5):
        pyautogui.press('space') # short cactus 
        print('Low cactus')

    if pyautogui.pixelMatchesColor(1221, 572, (172, 172, 172), tolerance=5):
        pyautogui.press('space') # birds      
        print('Bird')      
       