import pywhatkit as kit
import datetime

# Número no formato +55DDDNUMERO
numero = "+5511999999999"
mensagem = "Olá! Esta é uma mensagem automática enviada pelo bot em Python."

# Agendar para 1 minuto a frente
agora = datetime.datetime.now()
hora = agora.hour
minuto = agora.minute + 1

kit.sendwhatmsg(numero, mensagem, hora, minuto)
print("Mensagem agendada com sucesso!")
