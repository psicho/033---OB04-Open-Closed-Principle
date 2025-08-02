import unittest
from weapon import Weapon
from concrete_weapons import Sword, Bow, Axe, Staff
from fighter import Fighter
from monster import Monster

class TestWeapon(unittest.TestCase):
    """Тесты для оружия"""
    
    def test_sword_attack(self):
        """Тест атаки мечом"""
        sword = Sword()
        self.assertEqual(sword.attack(), "наносит удар мечом")
    
    def test_bow_attack(self):
        """Тест атаки луком"""
        bow = Bow()
        self.assertEqual(bow.attack(), "наносит удар из лука")
    
    def test_axe_attack(self):
        """Тест атаки топором"""
        axe = Axe()
        self.assertEqual(axe.attack(), "наносит удар топором")
    
    def test_staff_attack(self):
        """Тест атаки посохом"""
        staff = Staff()
        self.assertEqual(staff.attack(), "наносит удар посохом")

class TestFighter(unittest.TestCase):
    """Тесты для бойца"""
    
    def setUp(self):
        self.fighter = Fighter("Тестовый боец")
        self.sword = Sword()
    
    def test_fighter_without_weapon(self):
        """Тест бойца без оружия"""
        self.assertEqual(self.fighter.attack(), "Тестовый боец не имеет оружия")
    
    def test_fighter_with_weapon(self):
        """Тест бойца с оружием"""
        self.fighter.change_weapon(self.sword)
        self.assertEqual(self.fighter.attack(), "Тестовый боец наносит удар мечом")
    
    def test_change_weapon(self):
        """Тест смены оружия"""
        bow = Bow()
        self.fighter.change_weapon(self.sword)
        self.fighter.change_weapon(bow)
        self.assertEqual(self.fighter.attack(), "Тестовый боец наносит удар из лука")

class TestMonster(unittest.TestCase):
    """Тесты для монстра"""
    
    def setUp(self):
        self.monster = Monster("Тестовый монстр", 100)
    
    def test_monster_initial_health(self):
        """Тест начального здоровья монстра"""
        self.assertEqual(self.monster.health, 100)
        self.assertTrue(self.monster.is_alive())
    
    def test_monster_take_damage(self):
        """Тест получения урона"""
        self.monster.take_damage(30)
        self.assertEqual(self.monster.health, 70)
        self.assertTrue(self.monster.is_alive())
    
    def test_monster_defeat(self):
        """Тест победы над монстром"""
        defeated = self.monster.take_damage(100)
        self.assertTrue(defeated)
        self.assertFalse(self.monster.is_alive())
        self.assertEqual(self.monster.health, 0)

class TestOpenClosedPrinciple(unittest.TestCase):
    """Тесты демонстрирующие принцип открытости/закрытости"""
    
    def test_new_weapon_without_modifying_existing_code(self):
        """Тест добавления нового оружия без изменения существующего кода"""
        
        # Добавляем новое оружие без изменения существующих классов
        class Dagger(Weapon):
            def attack(self) -> str:
                return "наносит удар кинжалом"
        
        class MagicWand(Weapon):
            def attack(self) -> str:
                return "наносит магический удар"
        
        # Тестируем новое оружие
        dagger = Dagger()
        wand = MagicWand()
        
        self.assertEqual(dagger.attack(), "наносит удар кинжалом")
        self.assertEqual(wand.attack(), "наносит магический удар")
        
        # Тестируем с бойцом (существующий код работает без изменений)
        fighter = Fighter("Тестер")
        fighter.change_weapon(dagger)
        self.assertEqual(fighter.attack(), "Тестер наносит удар кинжалом")
        
        fighter.change_weapon(wand)
        self.assertEqual(fighter.attack(), "Тестер наносит магический удар")

if __name__ == "__main__":
    unittest.main(verbosity=2) 