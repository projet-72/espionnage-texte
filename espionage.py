from pynput import keyboard

lettres_tapees = []
suppression = []
def on_press(key):
    try:
        if key.char is not None:
            lettres_tapees.append(key.char)
    except AttributeError:
        if key == keyboard.Key.space:
            lettres_tapees.append(' ')
        elif key == keyboard.Key.enter:
            lettres_tapees.append('\n')
        elif key == keyboard.Key.backspace:
            if lettres_tapees:
                supprime = lettres_tapees.pop()
                suppression.append((supprime, len(lettres_tapees)))
def on_release(key):
    if key == keyboard.Key.esc:
        print("Texte tapé :\n", ''.join(lettres_tapees))
        print("\n suppressions :")
        for caractere, position in suppression:
            print(f"Supprimé '{caractere}' à la position {position}")
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
