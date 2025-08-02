class Monster:
    """Класс монстра"""
    
    def __init__(self, name: str = "Монстр", health: int = 100):
        self.name = name
        self.health = health
        self.max_health = health
    
    def take_damage(self, damage: int = 50) -> bool:
        """Получает урон и возвращает True если монстр побежден"""
        self.health -= damage
        if self.health <= 0:
            self.health = 0
            return True
        return False
    
    def is_alive(self) -> bool:
        """Проверяет, жив ли монстр"""
        return self.health > 0
    
    def get_health_status(self) -> str:
        """Возвращает статус здоровья монстра"""
        if self.health <= 0:
            return f"{self.name} побежден!"
        elif self.health < self.max_health * 0.3:
            return f"{self.name} сильно ранен (здоровье: {self.health})"
        elif self.health < self.max_health * 0.7:
            return f"{self.name} ранен (здоровье: {self.health})"
        else:
            return f"{self.name} в хорошем состоянии (здоровье: {self.health})" 