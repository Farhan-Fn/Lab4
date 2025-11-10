import RPi.GPIO as GPIO  # import RPi.GPIO module
from time import sleep 
from hal import hal_led as led

def init():
    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)
    GPIO.setup(22, GPIO.IN) 

def blinkled():
    led.init()  
    i=0

    while True:  
        if GPIO.input(22):         
            blinker(0.2)
        elif i<25:
            blinker(0.1)
            i=i+1
            
               

def blinker(timer):
    led.set_output(0, 1)  
    sleep(timer)
    led.set_output(0, 0)  
    sleep(timer)
  

def main():
    init()
    blinkled()

if __name__ == "__main__":
    main()

