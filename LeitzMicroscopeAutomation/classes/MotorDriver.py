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

    def __init__(self, config:Driverconfig, name):
        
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

    def enable(self):
        if self.config.ENA_pin is None:

            self.ena.off()

    
    def disable(self):

        if self.config.ENA_pin is None:

            self.ena.on()

    
    def set_direction(self, clockwise:bool):

        self.dir.value = 1 if clockwise else 0

    def move_steps(self, steps, speed):

        print(f"{self.name}-motor: {steps} steps at {speed} steps/second")

        if speed < 0:
            raise ValueError("Speed needs to be greater than 0")

        self.set_direction(steps >= 0)

        pulse_delay = 1 / (2 * speed)

        for _ in range (abs(steps)):

            self.pul.on()
            sleep(pulse_delay)

            self.pul.off()
            sleep(pulse_delay)



    def stop(self):

        self.pul.off()




