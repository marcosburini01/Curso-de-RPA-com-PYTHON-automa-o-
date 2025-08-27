import pyautogui as p

p.hotkey('win', 'r')
p.sleep(1)
p.write('C:\RPA.pbix')
p.sleep(1)
p.press('enter')
p.sleep(10)
p.click(x=3108, y=121)
p.sleep(7)
p.click(x=4071, y=19)
p.sleep(2)
p.click(x=3231, y=504)

# p.sleep(4)
# print(p.position())

