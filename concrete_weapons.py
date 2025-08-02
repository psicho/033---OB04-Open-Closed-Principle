from weapon import Weapon

class Sword(Weapon):
    """Класс меча"""
    
    def attack(self) -> str:
        return "наносит удар мечом"

class Bow(Weapon):
    """Класс лука"""
    
    def attack(self) -> str:
        return "наносит удар из лука"

class Axe(Weapon):
    """Класс топора"""
    
    def attack(self) -> str:
        return "наносит удар топором"

class Staff(Weapon):
    """Класс посоха"""
    
    def attack(self) -> str:
        return "наносит удар посохом" 