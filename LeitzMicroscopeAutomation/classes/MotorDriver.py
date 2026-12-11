from gpiozero import DigitalOutputDevice
from time import sleep
from dataclasses import dataclass
#steppermotor driver: TB6600(TB67S109A)

@dataclass
class Driverconfig:
    
    DIR_pin: int
    PUL_pin: int
    ENA_pin: int | None = None

    enable_active_low: bool = True

class TB6600MotorDriver:

    def __init__(self, config:Driverconfig, name): #intitialize TB6600 driver
        
        self.config = config
        self.name = name

        self.pul = DigitalOutputDevice(config.PUL_pin)
        self.dir = DigitalOutputDevice(config.DIR_pin)

        self.ena = (
            DigitalOutputDevice(config.ENA_pin)
            if config.ENA_pin is not None
            else None
        )

        pass

    def enable(self): #enable motor
        if self.config.ENA_pin is None:

            self.ena.off()

    
    def disable(self): #disable motor

        if self.config.ENA_pin is None:

            self.ena.on()

    
    def set_direction(self, clockwise:bool): #sets the direction of the motor

        self.dir.value = 1 if clockwise else 0

    def move_steps(self, steps, speed): #moves a certain amount of steps until it reaches the position

        print(f"{self.name}-motor: {steps} steps at {speed} steps/second")

        if speed < 0:
            raise ValueError("Speed needs to be greater than 0") #if the speed is less than 0, raise an error

        self.set_direction(steps >= 0)

        pulse_delay = 1 / (2 * speed)

        for _ in range (abs(steps)): #moves a pulse until it reached the requested steps

            self.pul.on()
            sleep(pulse_delay)

            self.pul.off()
            sleep(pulse_delay)


    def stop(self): #stops the motors

        self.pul.off()




