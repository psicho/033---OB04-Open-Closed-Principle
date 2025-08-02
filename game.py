from fighter import Fighter
from monster import Monster
from concrete_weapons import Sword, Bow, Axe, Staff

def demonstrate_open_closed_principle():
    """Демонстрирует принцип открытости/закрытости"""
    print("=== Демонстрация принципа открытости/закрытости ===\n")
    
    # Создаем бойца и монстра
    fighter = Fighter("Герой")
    monster = Monster("Дракон", 150)
    
    # Список доступного оружия
    weapons = [
        ("меч", Sword()),
        ("лук", Bow()),
        ("топор", Axe()),
        ("посох", Staff())
    ]
    
    # Демонстрируем бой с разным оружием
    for weapon_name, weapon in weapons:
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
            # Создаем нового монстра для следующего боя
            monster = Monster("Дракон", 150)
        
        print()

def demonstrate_easy_extension():
    """Демонстрирует легкость добавления нового оружия"""
    print("=== Демонстрация легкости расширения ===\n")
    
    # Добавляем новое оружие без изменения существующего кода
    from concrete_weapons import Weapon
    
    class Dagger(Weapon):
        """Новый тип оружия - кинжал"""
        def attack(self) -> str:
            return "наносит удар кинжалом"
    
    class MagicWand(Weapon):
        """Новый тип оружия - волшебная палочка"""
        def attack(self) -> str:
            return "наносит магический удар"
    
    # Используем новое оружие
    fighter = Fighter("Маг")
    monster = Monster("Гоблин", 80)
    
    new_weapons = [
        ("кинжал", Dagger()),
        ("волшебную палочку", MagicWand())
    ]
    
    for weapon_name, weapon in new_weapons:
        print(f"--- Бой с {weapon_name} ---")
        fighter.change_weapon(weapon)
        print(f"Боец выбирает {weapon_name}.")
        print(fighter.attack())
        monster.take_damage()
        print(monster.get_health_status())
        print()

if __name__ == "__main__":
    demonstrate_open_closed_principle()
    demonstrate_easy_extension()
    
    print("=== Принцип открытости/закрытости успешно продемонстрирован! ===")
    print("Новые типы оружия можно легко добавлять, не изменяя существующий код.") 