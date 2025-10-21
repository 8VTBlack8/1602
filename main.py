class Turtle:
    def __init__(self, x=0, y=0, s=1):
        self.x = x
        self.y = y
        self.s = s

    def go_up(self):
        self.y += self.s

    def go_down(self):
        self.y -= self.s

    def go_left(self):
        self.x -= self.s

    def go_right(self):
        self.x += self.s

    def evolve(self):
        self.s += 1

    def degrade(self):
        if self.s > 1:
            self.s -= 1
        else:
            raise ValueError("Ошибка: шаг s должен быть больше 0.")

    def count_moves(self, x2, y2):
        distance_x = abs(x2 - self.x)
        distance_y = abs(y2 - self.y)
        # Общее количество шагов для достижения цели
        total_distance = distance_x + distance_y
        # Количество движений = общее расстояние / шаг
        if self.s == 0:
            return float('inf')  # если шаг равен 0, черепашка не может двигаться
        return (total_distance + self.s - 1) // self.s  # округление вверх

if __name__ == "__main__":
    # Пример использования класса Turtle
    turtle = Turtle()  # Создаем черепашку с начальной позицией (0, 0) и шагом 1

    turtle.go_up()
    print(f"Итоговая позиция черепашки: ({turtle.x}, {turtle.y})")  # Позиция должна быть (0, 1)

    turtle.go_right()
    print(f"Итоговая позиция черепашки: ({turtle.x}, {turtle.y})")  # Позиция должна быть (1, 1)

    turtle.evolve()
    print(f"Шаг черепашки: {turtle.s}")  # Шаг должен быть 2

    moves = turtle.count_moves(5, 5)
    print(f"Минимальное количество движений до (5, 5): {moves}")

    turtle.degrade()
    print(f"Шаг черепашки после уменьшения: {turtle.s}")  # Шаг должен быть 1

