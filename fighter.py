from weapon import Weapon

class Fighter:
    """Класс бойца"""
    
    def __init__(self, name: str = "Боец"):
        self.name = name
        self.weapon: Weapon = None
    
    def change_weapon(self, weapon: Weapon) -> None:
        """Изменяет оружие бойца"""
        self.weapon = weapon
    
    def attack(self) -> str:
        """Выполняет атаку с текущим оружием"""
        if self.weapon is None:
            return f"{self.name} не имеет оружия"
        return f"{self.name} {self.weapon.attack()}"
    
    def get_weapon_name(self) -> str:
        """Возвращает название текущего оружия"""
        if self.weapon is None:
            return "без оружия"
        return self.weapon.__class__.__name__.lower() 