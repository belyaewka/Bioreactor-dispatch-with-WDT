from machine import Pin
from time import sleep
import requests
from config import INTERVAL
from bioreactor import STR
import machine
import gc


machine.freq(160000000)

gc.enable()
gc.collect()

# machine pin init
p4 = Pin(4, Pin.IN, Pin.PULL_UP)
p5 = Pin(5, Pin.IN, Pin.PULL_UP)

# tuple of initialized bioreactors
bioreac_list = (
                STR('STR', p4, logger),
                STR('WAVE', p5, logger),
                )

# main control loop
while True:
    
    wdt.feed()
    
    for bioreactor in bioreac_list:
        bioreactor.check_state()
        wdt.feed()
        sleep(INTERVAL)
        
       
    gc.collect()



