import time
from abc import ABC, abstractmethod

from background import Background

class Game():

    def __init__(self, width, height):
        self.width = width
        self.height = height


        self.background = Background(bytes())

    

    def run(self):
        self.loop()
        

    def loop(self):

        while self.run:
            print("Running...")
            event: Event = Event()
            self.handle_events(event)
            self.update()
            self.draw()
            time.sleep(1)


    def handle_events(self, event: Event) -> None:
        print("handling events")

    def update(self) -> None:
        print("updating...")

    def draw(self) -> None:
        print("Drawing...")


class Event():
    def __init__(self):
        return
    