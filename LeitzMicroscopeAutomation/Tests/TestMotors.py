import pigpio as pg
import time

ena_pin = 11
dir_pin = 13
pul_pin = 15

pi = pg.pi()

if not pi.connected:

    raise RuntimeError("cannot connect to pigpio")

try:
    pi.set_mode(pul_pin, pg.OUTPUT) #set pulse pin as OUTPUT
    pi.set_mode(dir_pin, pg.OUTPUT) #set direction pin as OUTPUT
    pi.set_mode(ena_pin, pg.OUTPUT) #set enable pin as OUTPUT

    pi.write(ena_pin,0)
    pi.write(dir_pin, 1)

    for _ in range (200):

        pi.write(pul_pin, 1)
        time.sleep(0.001)
        pi.write(pul_pin, 0)
        time.sleep(0.001)

        time.sleep(1)


    pi.write(dir_pin, 0)

    for _ in range (200):

        pi.write(pul_pin, 1)
        time.sleep(0.001)
        pi.write(pul_pin, 0)
        time.sleep(0.001)

        time.sleep(1)
    
finally:
    pi.write(pul_pin, 0)
    pi.stop
