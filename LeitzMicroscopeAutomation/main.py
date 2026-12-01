from classes.MotorClass import Motorconfig
from classes.MotorClass import steppermotor
from classes.MicroscopeController import MicroscopeController
from classes.MotorDriver import MotorDriver



def initialize_motors():

    #simulated drivers for the motors
    driver_x = MotorDriver()
    driver_y = MotorDriver()
    driver_z = MotorDriver()

    #configure motors
    x_config = Motorconfig()
    y_config = Motorconfig()
    z_config = Motorconfig()

    #set the motors to the drivers
    x_motor = steppermotor(x_config, driver=driver_x)
    y_motor = steppermotor(y_config, driver=driver_y)
    z_motor = steppermotor(z_config, driver=driver_z)

    #initialize motors
    x_motor.reset_position()
    y_motor.reset_position()
    z_motor.reset_position()

    #returns the motors
    return x_motor, y_motor, z_motor

def microscopefunction(x_motor, y_motor, z_motor):
        
    microscope = MicroscopeController(
       x_motor, y_motor, z_motor
)

    input_x = float(input("X = "))
    input_y = float(input("Y = "))
    input_z = float(input("Z = "))

    microscope.move_xy(input_x, input_y)
    microscope.move_z(input_z)
    
def move_motors(x_motor, y_motor, z_motor):

    x_motor.move(0)
    y_motor.move(0)
    z_motor.move(0)

def home(x_motor, y_motor, z_motor):

    x_motor.move_to(0)
    y_motor.move_to(0)
    z_motor.move_to(0)


def main():

    x_motor, y_motor, z_motor = initialize_motors()

    microscopefunction(x_motor, y_motor, z_motor)
    

if __name__ == "__main__":

    main()



    



    











    





    
    