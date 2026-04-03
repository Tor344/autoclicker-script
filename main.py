import time
import os

from PIL import ImageGrab
from pynput import keyboard
from pynput.mouse import Button, Controller


mouse = Controller()

count = 1
running = False
stop = False
position_mouse = None


def on_press(key):
    global running, stop, position_mouse

    if key == keyboard.Key.space:
        position_mouse = mouse.position
        print(f"Позиция сохранена: {position_mouse}")

    elif key == keyboard.Key.tab:
        running = True
        print("Запуск цикла")

    elif key == keyboard.Key.esc:
        stop = True
        print("Остановка")
    else:
        print(f'Получено событие клавиатуры {key}')


def main():
    global count, running, stop
    os.mkdir("result")

    listener = keyboard.Listener(on_press=on_press)
    listener.start()

    while True:
        if running:
            mouse.click(Button.left, 1)
            screenshot = ImageGrab.grab()
            screenshot.save(f"result/{count}_screenshot.png")

            print(f"Скриншот {count} сделан")
            count += 1

            time.sleep(1)

        if stop:
            break


if __name__ == '__main__':
    main()