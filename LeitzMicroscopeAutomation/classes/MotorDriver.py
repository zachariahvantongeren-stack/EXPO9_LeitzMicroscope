import pigpio as pg
import time
from dataclasses import dataclass
#steppermotor driver: TB6600(TB67S109A)

@dataclass
class Driverconfig:
    
    ENA_pin: int | None = None
    DIR_pin: int
    PUL_pin: int

    enable_active_low: bool = True

class TB6600MotorDriver:

    def __init__(self, config:Driverconfig, pi):
        self.pi = pi
        self.config = config

        self.pi.set_mode(config.PUL_pin, pg.OUTPUT)
        self.pi.set_mode(config.DIR_pin, pg.OUTPUT)

        if config.ENA_pin is not None:
            self.pi.set_mode(config.ENA_pin, pg.OUTPUT)

        pass

    def enable(self):
        if self.config.ENA_pin is None:
            return
        level = 0 if self.config.enable_active_low else 1
        self.pi.write(self.config.ENA_pin, level)

    
    def disable(self):
        if self.config.ENA_pin is None:
            return
        level = 1 if self.config.enable_active_low else 0
        self.pi.write(self.config.ENA_pin, level)

    
    def set_direction(self, clockwise:bool):
        if clockwise:
            self.pi.write(self.config.DIR_pin, 1)
        else:
            self.pi.write(self.config.DIR_pin, 0)


    def move_steps(self, steps, speed):

        print(f"simulate movement:{steps} steps at speed {speed}")

    def stop(self):
       
       self.pi.wave.tx.stop()

