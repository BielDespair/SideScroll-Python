
from contracts import Renderable


class Background(Renderable):
    
    def __init__(self, image: bytes):
        self.image = image


    def update(self, dt: float) -> None:
        raise NotImplemented()
    
    def draw(self, dt: float) -> None:
        raise NotImplemented()
