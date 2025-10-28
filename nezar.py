from ursina import *
from source import Ball
app=Ursina()
window.title = 'physics objects'
window.borderless = False
window.fullscreen = False
restitution = 0.7  # упругость
gravity = 15
friction = 0.98
table = Entity(
    model = 'cube',
    scale = (10,0.5, 10),
    position=(0,0,0),
    color=color.random_color(),
    collider='box',
    texute = 'white_cube'
)

def update():
    sk1.rotation_x+=7.5 * time.dt
    for i, ball in enumerate(balls):
        # Применяем гравитацию (учитывая массу)
        ball.velocity.y -= gravity * ball.mass * time.dt * 0.3

        # Применяем трение
        ball.velocity.x *= friction
        ball.velocity.z *= friction

        # Обновляем позицию
        ball.position += ball.velocity * time.dt

        # Проверяем столкновение с землей
        if ball.boom == False and ball.y <= table.y + ball.scale_y / 2 + 0.5:
            ball.y = table.y + ball.scale_y / 2 +0.5
            ball.velocity.y = -ball.velocity.y * restitution / 2  # отскок с учетом упругости

            # Добавляем небольшое случайное движение при отскоке
            if abs(ball.velocity.y) < 0.5:
                ball.velocity.y = 0
            # ⚙️ Проверяем, он "проваливается"

        if ball.x <= table.x - table.scale_x / 2:
            ball.boom = True

        # Проверяем столкновения между шарами
        for j, other_ball in enumerate(balls):
            if i != j:
                distance_between = distance(ball.position, other_ball.position)
                min_distance = ball.scale_x / 2 + other_ball.scale_x / 2

                if distance_between < min_distance:
                    # Простое столкновение - отталкивание
                    direction = (ball.position - other_ball.position).normalized()
                    force = (min_distance - distance_between) * 2

                    # Учитываем массу при столкновении
                    ball.velocity += direction * force / ball.mass
                    other_ball.velocity -= direction * force / other_ball.mass

                    # Проверяем столкновения между шарами
                    for j, other_ball in enumerate(balls):
                        if i != j:
                            distance_between = distance(ball.position, other_ball.position)
                            min_distance = ball.scale_x / 2 + other_ball.scale_x / 2

                            if distance_between < min_distance:
                                # Простое столкновение - отталкивание
                                direction = (ball.position - other_ball.position).normalized()
                                force = (min_distance - distance_between) * 2

                                ball.velocity += direction * force / ball.mass
                                other_ball.velocity -= direction * force / other_ball.mass





def input(key):
    if key =='w':
        balls[1].t = True

    if key =='w up':
        balls[1].t = False

    if key =='s':
        balls[1].d = True

    if key =='s up':
        balls[1].d = False

    if key =='a':
        balls[1].l = True

    if key =='a up':
        balls[1].l = False
    if key =='d':
        balls[1].r = True

    if key =='d up':
        balls[1].r = False

editor_camera = EditorCamera()
editor_camera.position = (0, 10, -20)
editor_camera.rotation_x = 30

balls = []
balls.append(Ball(position=(-2,90,0), mass=1))
balls.append(Ball(position=(0,45,0), mass=2, radius=0.6))
balls[1].texture = 'rainbow'
balls.append(Ball(position=(2,20,0), mass=3, radius=0.8))
sk1=Sky(texture='sky_sunset')
app.run()