import pyautogui as p

p.doubleClick(x=2463, y=168)
p.sleep(4)
p.write('www.udemy.com')
janela = p.getActiveWindow()
janela.maximize()
p.press('enter')
p.sleep(3)

localPesq = p.locateOnScreen('Pesquisa.png', confidence=0.90)
localPesquisa = p.center(localPesq)
xPesquisa, yPesquisa = localPesquisa
p.moveTo(xPesquisa, yPesquisa)
p.click(xPesquisa, yPesquisa)
p.sleep(1)
p.write('Charles Lima')
p.press('enter')
p.sleep(3)
p.screenshot('Cursos.png')
p.sleep(3)

localClo = p.locateOnScreen('Close.png', confidence=0.90)
localClose = p.center(localClo)
xClose, yClose = localClose
p.moveTo(xClose, yClose)
p.click(xClose, yClose)




# p.sleep(2)
# print(p.position())
