from machine import Pin, UART, I2C
import utime
from lcd_api import LcdApi
from i2c_lcd import I2cLcd

i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)
lcd = I2cLcd(i2c, 0x27, 2, 16)

uart = UART(1, baudrate=9600, tx=Pin(4), rx=Pin(5))

pins = [Pin(6, Pin.IN), Pin(7, Pin.IN), Pin(8, Pin.IN), Pin(9, Pin.IN), Pin(10, Pin.IN)]

english = [
    "NIL", "I NEED WATER", "I NEED FOOD", "I NEED MEDICINE", "TOILET",
    "I NEED COFFEE", "I NEED SWEETS", "I NEED TO GO OUT", "I NEED TO GET UP", "I NEED HELP",
    "I WANT TO SLEEP", "I AM HUNGRY", "I AM THIRSTY", "CALL NURSE", "TOO COLD", "TOO HOT"
]

tamil = [
    "NIL", "THANNI VENUM", "UNAVU VENUM", "MARUNTHU VENUM", "RESTROOM POGANUM",
    "COFFEE VENUM", "INIPPU VENUM", "VELIYA POGANUM", "EZHUNTHUKA VENUM", "UTHAVI VENUM",
    "THOONGANUM", "PASIKKUDHU", "DAHIKKUDHU", "NURSE VANGA", "COLD A IRUKKU", "HOT A IRUKKU"
]

def send_dfplayer_cmd(folder, file):
    cmd = bytearray([
        0x7E, 0xFF, 0x06, 0x03, 0x00, folder, file, 0xEF
    ])
    uart.write(cmd)

while True:
    bits = [pin.value() for pin in pins]
    gesture = (bits[3] << 3) | (bits[2] << 2) | (bits[1] << 1) | bits[0]
    lang = bits[4]

    if lang == 0:
        phrase = english[gesture]
        send_dfplayer_cmd(1, gesture + 1)
    else:
        phrase = tamil[gesture]
        send_dfplayer_cmd(2, gesture + 1)

    lcd.clear()
    lcd.putstr(phrase)
    utime.sleep(1.5)
