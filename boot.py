# This file is executed on every boot (including wake-boot from deepsleep)
import esp
import uos
# esp.osdebug(None)
# import webrepl
# webrepl.start()
# import ubinascii
import machine
from config import SSID, KEY, LOG_FILE, WDT_TIMEOUT
from ntp_config import settime, get_time_strings
import gc
from uping import ping
from file_logger import FileLogger

machine.freq(160000000)


# wdt init
wdt = machine.WDT(timeout=WDT_TIMEOUT)
wdt.feed()

# garbage collector
gc.enable()
gc.collect()
# print(gc.mem_free())

# configure logger
logger = FileLogger(LOG_FILE)
logger.clear_file()
gc.collect()
wdt.feed()

def set_time_date():
    try:
        settime()
        print(f"{get_time_strings()} Time was succesfully syncronized")
        logger.log(f"{get_time_strings()} NTP was succesfully syncronized")
        wdt.feed()
    except:
        logger.log(f"{get_time_strings()} NTP is not synchronized (MODULE=ntp_config, FUNC=settime()")
        
        

def do_connect():
    import network
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)

    if not wlan.isconnected():
        print('Connecting to network.......')
        wlan.connect(SSID, KEY)
        while not wlan.isconnected():
            pass
    print('Network config:', wlan.ifconfig())
    logger.log(f"{get_time_strings()} Wi-Fi connection is OK")
    wdt.feed()

def network_verify():
    return bool(ping('8.8.8.8', count=10)[1])

# device start and Wifi connect
print('Device starting .....')

do_connect()
wdt.feed()

# check internet connection and if its OK, get NTP time for system
if network_verify():
    logger.log(f"{get_time_strings()} Internet connection is OK")
    print("Internet connection is OK")
    set_time_date()
    wdt.feed()
    
else:    
    logger.log(f"{get_time_strings()} Internet connection is failed !")
    print("Internet connection is failed !")
    machine.reset()

gc.collect()
wdt.feed()