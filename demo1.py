import pyautogui
import time
import webbrowser

#step1:open browser
time.sleep(5)
webbrowser.open("https://www.youtube.com/")
time.sleep(15)

#step2:click or search for (adjust x,y to  your screen)
pyautogui.click(375,148)# Adjust as needed
time.sleep(10)

#step3: type the search query
pyautogui.write("lamborghini urus  vs bmw xm ", interval=0.5)
pyautogui.press("enter")
time.sleep(5)#wait for results to load

#step 4:click first link(adjust x,y to the first link's location)
pyautogui.click(467,363)#adjust as needed