from typing import Generic, List, TypeVar

class ColecaoGenerico(Generic[T]):
    def __init__(self):
        self.itens = List[T] = []