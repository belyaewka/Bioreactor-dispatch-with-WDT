"""class for bioreactor alarm"""

import requests
from config import URL_TO_SEND, TIMEOUT
from time import sleep
import machine
from ntp_config import get_time_strings
import gc


class STR:    
    def __init__(self, name, pin, logger, alarm_flag=False):
        self.name = name
        self.pin = pin
        self.logger = logger
        self.alarm_flag = alarm_flag
        self.alarm_msg = f'\U0001F198 Bioreactor {self.name} common alarm activated !'
        self.alarmoff_msg = f'\U00002705 Bioreactor {self.name} alarm cleared'
        
    def send_notification(self, url, timeout=TIMEOUT):
        """send message via telegram bot to telegram chat"""
        try:
            sleep(1)
            r = requests.post(url, timeout=timeout)
#             print(r.status_code)        
        except:
            self.logger.log(f'{get_time_strings()} Cannot send notification')
            machine.reset()
            
            
    def alarm_activation(self):
        """check and set alarm flag to True"""
        if self.pin.value() == 0 and not self.alarm_flag:
            sleep(1)
            self.alarm_flag = True
            print(self.alarm_flag, 'Alarm ON')
            
            self.send_notification(URL_TO_SEND + self.alarm_msg)
            self.logger.log(f'{get_time_strings()} Bioreactor {self.name} alarm activated!')
            
    def alarm_deactivation(self):
        """check and set alarm flag to False"""
        if self.pin.value() == 1 and self.alarm_flag:
            sleep(1)
            self.alarm_flag = False
            print(self.alarm_flag, 'Alarm OFF')
            
            self.send_notification(URL_TO_SEND + self.alarmoff_msg)
            self.logger.log(f'{get_time_strings()} Bioreactor {self.name} alarm cleared!')
              
    
    def check_state(self):
        print(self.name, self.pin.value(), self.alarm_flag, sep=' ')
        self.alarm_activation()
        self.alarm_deactivation()
        gc.collect()
        
        
        
        
        
