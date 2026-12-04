from classes.MotorClass import Motorconfig
from classes.MotorClass import steppermotor
from classes.MicroscopeController import MicroscopeController
from classes.MotorDriver import TB6600MotorDriver,Driverconfig
import pigpio as pg

def initialize_motors():

    # VALUES FOR MOTORCONFIGURATION ARE NOT THE REAL VALUES

    #configure x-axis motor
    x_config = Motorconfig(
        steps_per_revolutions= 200,
        microstepping= 8,
        gear_ratio= 10,
        travel_per_revolution= 2.0
    )
    #configure y-axis motor
    y_config = Motorconfig(
        steps_per_revolutions= 200,
        microstepping= 8,
        gear_ratio= 10,
        travel_per_revolution= 2.0
    )
    #configure z-axis motor
    z_config = Motorconfig(
        steps_per_revolutions= 200,
        microstepping= 8,
        gear_ratio= 10,
        travel_per_revolution= 2.0
    )

    #simulated drivers for the motors
    x_driver_config = Driverconfig(
        ENA_pin = 1,
        PUL_pin = 1,
        DIR_pin = 1
    )
    y_driver_config = Driverconfig(
        ENA_pin = 1,
        PUL_pin = 1,
        DIR_pin = 1
    )
    z_driver_config = Driverconfig(
        ENA_pin = 1,
        PUL_pin = 1,
        DIR_pin = 1
    )

    pi = pg.pi()

    x_driver = TB6600MotorDriver(pi, x_driver_config)
    y_driver = TB6600MotorDriver(pi, y_driver_config)
    z_driver = TB6600MotorDriver(pi, z_driver_config)

    #set the motors to the drivers
    x_motor = steppermotor(x_config, x_driver)
    y_motor = steppermotor(y_config, y_driver)
    z_motor = steppermotor(z_config, z_driver)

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



    



    











    





    
    