import turtle

# Одна рекурсивна крива Коха
def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)

#Повна сніжинка Коха (3 сторони трикутника)
def koch_snowflake(order, size=300):
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-size / 2, size / 3)
    t.pendown()

    # Сніжинка складається з 3 кривих Коха
    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)

    window.mainloop()

# Запит рівня рекурсії та запуск
def main():
    try:
        level = int(input("Введіть рівень рекурсії (0–6): "))
        if level < 0:
            raise ValueError
    except ValueError:
        print("Некоректний ввід. Потрібно ввести ціле число ≥ 0.")
        return

    koch_snowflake(level)

if __name__ == "__main__":
    main()
