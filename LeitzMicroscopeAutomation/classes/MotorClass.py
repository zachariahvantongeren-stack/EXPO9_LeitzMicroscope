from dataclasses import dataclass


@dataclass
class Motorconfig:

    """
    Controls an individual stepper motor.

    Handles:
    - Converting movement distances into motor steps.
    - Managing speed and acceleration settings.
    - Tracking estimated motor position.
    - Sending movement commands to the motor driver.
    """

    steps_per_revolutions: int
    microstepping: int 
    gear_ratio: int 
    travel_per_revolution: float
    speed: int
    acceleration: float = 1.0

    max_speed: float = 20.0



class steppermotor:
    
    """
    initializing the steppermotor class
    """

    def __init__(self, config:Motorconfig, driver):

        self.config = config
        self.driver = driver

        self.position = 0.0
        self.target_position = 0.0

        self.speed = config.speed

        self.is_homed = False
        self.is_moving = False

        pass

    def distance_to_steps(self, distance):

        """
        Converts a movement distance in mm into motor steps.

        Takes the motor specifications and mechanical
        transmission into account.


        converting steps into mm
        formula = Steps = S * M * G / T
        """

        steps_per_mili = (

            (self.config.steps_per_revolutions * self.config.microstepping * self.config.gear_ratio) / self.config.travel_per_revolution
        )

        return (distance * steps_per_mili)
    

    def set_speed(self, speed):

        #speed cannot be negative 
        if speed < 0:
            print("speed cannot be negative")


        #speed cannot exceed maximum speed
        if speed > self.config.max_speed:

            print("cannot exceed max speed")

        
        self.speed = speed
        
        pass

    def set_accelaration(self, initialSpeed, targetSpeed): #sets the accelaration of the motors
        accelaration = self.accelaration

        if accelaration <= 0:
            raise ValueError("accelaration must be greater than zero")

        distance = (targetSpeed**2 - initialSpeed**2)/2*accelaration

        return distance
    
    
    #method is the relative movement (moves a distance based on current position)
    def move(self, distance):

       target = self.target_position + distance

       self.move_to(target)

    pass


    #method for absolute movement(moves to a specific location)
    def move_to(self, position):

        distance = position - self.position

        steps = round(self.distance_to_steps(distance))

        self.target_position = position

        self.driver.move_steps(steps, self.speed)
        self.position = position 

        pass

   
    def home(self):

        #move towards microswitch, check state of switch, stop the motor. set position to zero
        pass

    def reset_position(self):

        #resets the position of the motors
        self.position = 0.0
        self.target_position = 0.0
        self.is_homed = False

        pass

    