import rpa as r
import pyautogui as p

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import pandas as pd


r.init()
r.url('https://www.melhorcambio.com/dolar-hoje')
p.sleep(10)
janela = p.getActiveWindow()
janela.maximize()
dolor_comercial = r.read('//*[@id="comercial"]') #captura imagem ou texto
r.close()

#texto do email
texto_email =   dolor_comercial + ' Hoje: ' + str(pd.Timestamp('today'))

# email remetente, senha, destinatário
de = 'seugmail@gmail.com'
senha = '**sua senha de aplicativo**'
para = 'destinatario@gmail.com'
#para02 = ''

# Setup the MIME
message = MIMEMultipart()
message['From'] = de
message['To'] = para
#message['To'] = para02
message['Subject'] = 'Cotação do dolar'   #Título do e-mail

# Corpo do E-mail com anexos
message.attach(MIMEText(texto_email, 'plain'))

# Create SMTP session for sending the mail
session = smtplib.SMTP('smtp.gmail.com', 587)  # Usuário do Gmail com porta
session.starttls()  # Habilita a segurança
session.login(de, senha)  # Login e senha de quem envia o e-mail
texto = message.as_string()
session.sendmail(de, para, texto)
session.quit()
