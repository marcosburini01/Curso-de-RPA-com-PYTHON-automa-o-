import rpa as r
import pyautogui as p


#r.setup()
r.init()
r.url('https://google.com')
aba = p.getActiveWindow()
aba.maximize()
p.sleep(2)
r.type('//*[@id="APjFqb"]', 'RPA')
r.wait(2.0)
p.click(x=869, y=516)
r.wait(2.0)
r.snap('page', 'rpa_page.png')
r.wait(2.0)
r.close()


