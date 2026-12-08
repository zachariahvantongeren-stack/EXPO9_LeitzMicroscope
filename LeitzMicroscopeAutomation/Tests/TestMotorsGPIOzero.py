
from gpiozero import DigitalOutputDevice
from time import sleep

# BCM GPIO pin numbers
ena_pin = 17
dir_pin = 27
pul_pin = 22

# Initialize GPIO outputs
ena = DigitalOutputDevice(ena_pin, initial_value=False)
direction = DigitalOutputDevice(dir_pin, initial_value=False)
pulse = DigitalOutputDevice(pul_pin, initial_value=False)

try:
    # Enable motor driver (assuming active-low ENA)
    ena.off()

    # First direction
    direction.on()

    for _ in range(200):
        pulse.on()
        sleep(0.001)
        pulse.off()
        sleep(0.001)

    sleep(1)

    # Reverse direction
    direction.off()

    for _ in range(200):
        pulse.on()
        sleep(0.001)
        pulse.off()
        sleep(0.001)

    sleep(1)

finally:
    pulse.off()
    ena.off()  # Change to ena.on() if required to disable your driver
    pulse.close()
    direction.close()
    ena.close()
