import pygame
import time

pygame.mixer.init()

pygame.mixer.music.load(r"D:\vscode\aivoicecall\audio\<replace_with_generated_filename>.mp3")
pygame.mixer.music.play()

while pygame.mixer.music.get_busy():
    time.sleep(0.1)

pygame.mixer.music.unload()

print("Finished")