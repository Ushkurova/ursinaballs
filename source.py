import timeit

from ursina import *

class Ball(Entity):
    def __init__(self, position, mass=1, color=color.random_color(), radius=0.5):
        super().__init__(
            model='sphere',
            position = position,
            scale = radius,
            color = color,
            collider='sphere'
        )
        self.mass = mass
        self.velocity = Vec3(0, 0, 0)
        self.gravity = -9.81 * mass
        self.on_ground = False
        self.r=False
        self.l=False
        self.t=False
        self.d=False
        self.boom=False

    def update(self):


        if self.r:
            self.velocity.x += 10* time.dt
            #self.angular_velocity.z -= time.dt *10
            self.rotation_z +=  time.dt * 140
            #self.rotation_z+=self.angular_velocity.z * time.dt * 30
        if self.l:
            self.velocity.x -= 10* time.dt
            #self.angular_velocity.z += time.dt *10
            self.rotation_z -=  time.dt * 140
           # self.rotation_z+=self.angular_velocity.z * time.dt * 30
        if self.t:
            self.velocity.z += 10* time.dt
            #self.angular_velocity.z -= time.dt *10
            self.rotation_x += time.dt * 140
           # self.rotation_z-=self.angular_velocity.z * time.dt * 30
        if self.d:
            self.velocity.z -= 10* time.dt
            #self.angular_velocity.z += time.dt *10
            self.rotation_x -= time.dt * 140
            #self.rotation_z+=self.angular_velocity.z * time.dt * 30
        #self.position += self.velocity*time.dt

