#steppermotor driver: TB6600(TB67S109A)

class TB6600MotorDriver:

    def move_steps(self, steps, speed):

        print(f"simulate movement:{steps} steps at speed {speed}")

    def stop(self):

        print("motor STOPPED")
