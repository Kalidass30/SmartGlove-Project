from lcd_api import LcdApi
from machine import I2C
import utime

class I2cLcd(LcdApi):

    def __init__(self, i2c, i2c_addr, num_lines, num_columns):
        self.i2c = i2c
        self.i2c_addr = i2c_addr
        super().__init__(num_lines, num_columns)

    def clear(self):
        self.i2c.writeto(self.i2c_addr, b'\x01')
        utime.sleep_ms(2)

    def putstr(self, string):
        for char in string:
            self.i2c.writeto(self.i2c_addr, bytes(char, 'utf-8'))
