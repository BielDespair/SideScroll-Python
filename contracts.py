from abc import ABC, abstractmethod


class Renderable(ABC):
    @abstractmethod
    def update(self, dt: float) -> None:
        pass


    @abstractmethod
    def draw(self, dt: float) -> None:
        pass