"""NTP module"""

import machine
import time
import config
import socket
import struct
import select
from time import gmtime


def get_ntp_time(hrs_offset=0):
    NTP_DELTA = 3155673600 if gmtime(0)[0] == 2000 else 2208988800
    NTP_QUERY = bytearray(48)
    NTP_QUERY[0] = 0x1B
    try:
        addr = socket.getaddrinfo(config.NTP_HOST, 123)[0][-1]
    except OSError:
        return 0
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    poller = select.poll()
    poller.register(s, select.POLLIN)
    try:
        s.sendto(NTP_QUERY, addr)
        if poller.poll(3000):  # time in milliseconds
            msg = s.recv(48)
            val = struct.unpack("!I", msg[40:44])[0]  # Can return 0
            return max(val - NTP_DELTA + hrs_offset * 3600, 0)
    except OSError:
        pass  # LAN error
    finally:
        s.close()
    return 0  # Timeout or LAN error occurred


def settime():
    t = get_ntp_time(config.OFFSET)
    if t == 0:
        raise OSError
    tm = time.gmtime(t)
    machine.RTC().datetime((tm[0], tm[1], tm[2], tm[6] + 1, tm[3], tm[4], tm[5], 0))


# def ntp(tft, row: int):
#     try:
#         settime()
#         tft.text(font_sys, "NTP is synchronized", 10, row*15, st7789.WHITE, st7789.BLACK)
#     except:
#         tft.text(font_sys, "NTP is not synchronized", 10, row*15, st7789.RED, st7789.BLACK)
#         tft.text(font_sys, "Fix the problem, then reboot", 10, (row+1)*15, st7789.RED, st7789.BLACK)
#         return

def get_time_strings()->str:
    """Function returns date and time string for logging message"""
    year, month, day, hour, minute, second, weekday, yearday = time.localtime()
    
    minute = minute if (len(str(minute)) == 2) else ('0' + str(minute))
    hour = hour if (len(str(hour)) == 2) else ('0' + str(hour))
    
    date_string = f"{day}/{month}/{year}"
    time_string = f"{hour}:{minute}"
    
    return date_string + ' ' + time_string

