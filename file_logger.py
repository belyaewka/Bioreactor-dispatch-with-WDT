"""simple class for logging in file"""
import uos
from config import MAX_LOG_SIZE


class FileLogger:
    def __init__(self, filename, filemode='a', encoding='utf-8'):
        self.filename = filename
        self.filemode = filemode
        self.encoding = encoding
    
    def log(self, msg):
        """write the message to the log file"""
        with open(self.filename, mode=self.filemode, encoding=self.encoding) as f:
            f.write(msg +'\n')
    
    def check_size(self):
        """check the log file size and remove if it's more than MAX_LOG_SIZE"""
        info = uos.stat(self.filename)
        filesize = info[6]
        del info
        print(f'Log file {self.filename} size = {filesize} bytes')
        if filesize >= MAX_LOG_SIZE:
            return True
        return False
    
    def clear_file(self):
        """remove log file and write last 5 lines"""
        if self.check_size():
            with open(self.filename, mode='r', encoding=self.encoding) as full_file:
                res = full_file.readlines()[-1:-6:-1]
                last_lines = tuple(x.strip() for x in res[::-1])
                del res
                
            print(f'{self.filename} will be cleared')
            uos.remove(self.filename)
            
            self.log('Log file was cleared')
            
            for line in last_lines:
                self.log(line)
                
            del last_lines
            

            

    