import pyautogui
import time


print("hello world")

#mouse operation
time.sleep(3)
"""pyautogui.rightClick(110,97)
print("hello world")
pyautogui.click(936,522)
time.sleep(5)

pyautogui.doubleClick(110,97)
time.sleep(10)

#print("Starting drag...")

# Move mouse to starting point
pyautogui.moveTo(110, 97, duration=1)

# Drag to a new location
pyautogui.dragTo(93, 522, duration=1, button='left')

print("Drag completed!")
time.sleep(10)
print("Scrolling down...")
pyautogui.scroll(-500)

time.sleep(1)

# Scroll up
print("Scrolling up...")
pyautogui.scroll(500)

print("Scroll completed!")


#keyboard operation
time.sleep(5)

pyautogui.click(573,347)

time.sleep(3)

#pyautogui.typewrite("lamborghiniurus purchased successfully")
#pyautogui.write("python rpa_demo_1.py")

#pyautogui.press('enter')

pyautogui.hotkey('ctrl','a')
"""
#image_screenshot

location = pyautogui.locateOnScreen('copilot.png', confidence=0.8)

print(location)

time.sleep(7)

pyautogui.click(pyautogui.center(location))
print(pyautogui.size())
time.sleep(5)

pyautogui.click(pyautogui.center(location))
print(pyautogui.size())

time.sleep(5)
ss=pyautogui.screenshot()
ss.save("demo.png")
