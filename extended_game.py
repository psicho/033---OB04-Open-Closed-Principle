from weapon import Weapon
from fighter import Fighter
from monster import Monster

# Расширение системы оружия без изменения существующего кода
class FireSword(Weapon):
    """Огненный меч с дополнительным эффектом"""
    def attack(self) -> str:
        return "наносит огненный удар мечом"

class IceBow(Weapon):
    """Ледяной лук с замораживающим эффектом"""
    def attack(self) -> str:
        return "наносит ледяной удар из лука"

class LightningAxe(Weapon):
    """Молниевый топор с электрическим эффектом"""
    def attack(self) -> str:
        return "наносит молниевый удар топором"

class HealingStaff(Weapon):
    """Исцеляющий посох"""
    def attack(self) -> str:
        return "наносит исцеляющий удар посохом"

class PoisonDagger(Weapon):
    """Отравленный кинжал"""
    def attack(self) -> str:
        return "наносит отравленный удар кинжалом"

def demonstrate_extended_weapons():
    """Демонстрирует расширенную систему оружия"""
    print("=== Расширенная система оружия ===\n")
    
    # Создаем бойца и монстра
    fighter = Fighter("Элитный воин")
    monster = Monster("Демон", 200)
    
    # Новые типы оружия
    extended_weapons = [
        ("огненный меч", FireSword()),
        ("ледяной лук", IceBow()),
        ("молниевый топор", LightningAxe()),
        ("исцеляющий посох", HealingStaff()),
        ("отравленный кинжал", PoisonDagger())
    ]
    
    # Демонстрируем бой с новым оружием
    for weapon_name, weapon in extended_weapons:
        print(f"--- Бой с {weapon_name} ---")
        
        # Боец выбирает оружие
        fighter.change_weapon(weapon)
        print(f"Боец выбирает {weapon_name}.")
        
        # Выполняем атаку
        attack_result = fighter.attack()
        print(attack_result)
        
        # Монстр получает урон
        monster_defeated = monster.take_damage()
        print(monster.get_health_status())
        
        if monster_defeated:
            print("Монстр побежден!")
            monster = Monster("Демон", 200)
        
        print()

def demonstrate_weapon_combinations():
    """Демонстрирует комбинации оружия"""
    print("=== Комбинации оружия ===\n")
    
    fighters = [
        Fighter("Огненный рыцарь"),
        Fighter("Ледяной лучник"),
        Fighter("Молниевый берсерк"),
        Fighter("Исцеляющий маг"),
        Fighter("Темный убийца")
    ]
    
    weapons = [
        FireSword(),
        IceBow(),
        LightningAxe(),
        HealingStaff(),
        PoisonDagger()
    ]
    
    monster = Monster("Титан", 300)
    
    for i, (fighter, weapon) in enumerate(zip(fighters, weapons)):
        print(f"--- {fighter.name} вступает в бой ---")
        fighter.change_weapon(weapon)
        print(f"{fighter.name} выбирает {weapon.__class__.__name__.lower()}.")
        print(fighter.attack())
        
        monster_defeated = monster.take_damage()
        print(monster.get_health_status())
        
        if monster_defeated:
            print("Титан побежден!")
            monster = Monster("Титан", 300)
        
        print()

if __name__ == "__main__":
    demonstrate_extended_weapons()
    demonstrate_weapon_combinations()
    
    print("=== Расширение системы завершено успешно! ===")
    print("Добавлено 5 новых типов оружия без изменения существующего кода.")
    print("Принцип открытости/закрытости полностью соблюден.") 