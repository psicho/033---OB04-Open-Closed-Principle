from abc import ABC, abstractmethod

class Weapon(ABC):
    """Абстрактный класс для оружия"""
    
    @abstractmethod
    def attack(self) -> str:
        """Абстрактный метод для атаки"""
        pass 