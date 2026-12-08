from classes.MotorClass import Motorconfig
from classes.MotorClass import steppermotor
from classes.MicroscopeController import MicroscopeController
from classes.MotorDriver import TB6600MotorDriver
from classes.MotorDriver import Driverconfig


#SIMULATE RASPBERRY PI PINS WITH MOCKFACTORY
from gpiozero import Device
from gpiozero.pins.mock import MockFactory

Device.pin_factory = MockFactory()


def initialize_motors():
    # VALUES FOR MOTORCONFIGURATION ARE NOT THE REAL VALUES!!!!!

    print("initializing motors...")

    #configure x-axis motor
    x_config = Motorconfig(
        steps_per_revolutions= 200,
        microstepping= 8,
        gear_ratio= 10,
        travel_per_revolution= 2.0,
        speed= 1000
    )
    #configure y-axis motor
    y_config = Motorconfig(
        steps_per_revolutions= 200,
        microstepping= 8,
        gear_ratio= 10,
        travel_per_revolution= 2.0,
        speed= 1000
    )
    #configure z-axis motor
    z_config = Motorconfig(
        steps_per_revolutions= 200,
        microstepping= 8,
        gear_ratio= 10,
        travel_per_revolution= 2.0,
        speed= 1000
    )

    #initializing pins for the motor driver configuration
    x_driver_config = Driverconfig(
        ENA_pin = 18,
        PUL_pin = 23,
        DIR_pin = 24
    )
    y_driver_config = Driverconfig(
        ENA_pin = 17,
        PUL_pin = 27,
        DIR_pin = 22
    )
    z_driver_config = Driverconfig(
        ENA_pin = 16,
        PUL_pin = 20,
        DIR_pin = 21
    )

    #setting the configured driver to a driver variable
    x_driver = TB6600MotorDriver(x_driver_config, "X")
    y_driver = TB6600MotorDriver(y_driver_config, "Y")
    z_driver = TB6600MotorDriver(z_driver_config, "Z")

    #set the motors to the driver variable
    x_motor = steppermotor(x_config, x_driver)
    y_motor = steppermotor(y_config, y_driver)
    z_motor = steppermotor(z_config, z_driver)

    #finishing initializing motors by resetting the position
    x_motor.reset_position()
    y_motor.reset_position()
    z_motor.reset_position()

    print("motors initialized")

    #returns the motors
    return x_motor, y_motor, z_motor

def microscopefunction(x_motor, y_motor, z_motor):
        
    microscope = MicroscopeController(
       x_motor, y_motor, z_motor
)
    
    input_x = float(input("X = "))
    input_y = float(input("Y = "))
    input_z = float(input("Z = "))


    microscope.move_x(input_x)
    microscope.move_y(input_y)
    microscope.move_z(input_z)

    print("movement complete")
    
def move_motors(x_motor, y_motor, z_motor):

    x_motor.move(0)
    y_motor.move(0)
    z_motor.move(0)

def home(x_motor, y_motor, z_motor):

    x_motor.move_to(0)
    y_motor.move_to(0)
    z_motor.move_to(0)


def main():

    print("main.py starting") #print that main has started

    x_motor, y_motor, z_motor = initialize_motors() 

    microscopefunction(x_motor, y_motor, z_motor)
    

#go to the main method when the method name is "main"
if __name__ == "__main__":
    main()



    



    











    





    
    