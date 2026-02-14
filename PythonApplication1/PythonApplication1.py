import copy

class Character:
    def __init__(self, name, role, skills):
        self.name = name
        self.role = role
        self.skills = skills  # Допустим, это список

    def clone(self):
        # deepcopy копирует не только объект, но и все вложенные структуры (списки и т.д.)
        return copy.deepcopy(self)

    def __str__(self):
        return f"{self.name} ({self.role}) — Навыки: {self.skills}"

# 1. Создаем "Прототип" — базового воина
base_warrior = Character("Рыцарь", "Боец", ["Удар мечом", "Блок"])

# 2. Клонируем прототип, чтобы создать новых персонажей
hero_1 = base_warrior.clone()
hero_1.name = "Артур"

hero_2 = base_warrior.clone()
hero_2.name = "Ланселот"
hero_2.skills.append("Верховая езда")

# Проверяем результат
print(f"Прототип: {base_warrior}")
print(f"Герой 1:  {hero_1}")
print(f"Герой 2:  {hero_2}")
