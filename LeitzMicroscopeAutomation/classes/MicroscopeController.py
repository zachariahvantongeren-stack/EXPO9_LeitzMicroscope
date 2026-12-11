
#class to control microscope movements

class MicroscopeController:

    #initialize the motors
    def __init__(self, x_motor, y_motor, z_motor):

        self.x_motor = x_motor
        self.y_motor = y_motor
        self.z_motor = z_motor

    #move in the X direction
    def move_x(self,x):

        self.x_motor.move_to(x)
    #move in the Y direction
    def move_y(self,y):
        
        self.y_motor.move_to(y)
        
    #move in the Z direction
    def move_z(self, z):

        self.z_motor.move_to(z)

    #stop all the motors
    def stop_all_motors(self):

        self.x_motor.stop()
        self.y_motor.stop()
        self.z_motor.stop()
