from machine import Pin
from ir_tx import Player
import time
from sys import platform

from button_helper import Button

import machine, neopixel, time
pixel_pin = 16
debug_pin = machine.Pin(26, machine.Pin.OUT, value=0)
pixel = neopixel.NeoPixel(machine.Pin(pixel_pin), 1)
print("IR Starting")

class FanSpeed:
    LOW = 0
    MEDIUM = 1

class Mode:
    COOL = 0
    HEAT = 1

temp = 25
fan = FanSpeed.LOW
off = True
mode = Mode.COOL

btnOff = Button(13)
btnTempUp = Button(12)
btnTempDown = Button(11)
btnFanLow = Button(9)
btnFanMed = Button(8)
btnCool = Button(7)
btnHeat = Button(6)

tx_pin = Pin(15, Pin.OUT, value=0)
# rx_pin = Pin(14, Pin.IN)

player = Player(tx_pin, 38_000, False, 250)

family_ac_off_code = [
    8988, 4462,  560, 1698,  554, 1674,  556, 584,  532, 606,  556, 584,  
    556, 584,  556, 1672,  554, 1674,  556, 1674,  556, 1672,  556, 1672,  
    554, 584,  532, 608,  556, 584,  556, 584,  556, 1674,  556, 584,  
    556, 584,  554, 584,  554, 586,  532, 608,  556, 1672,  556, 1674,  
    556, 1672,  534, 606,  556, 584,  556, 586,  532, 606,  534, 606,  
    556, 584,  554, 586,  556, 584,  556, 584,  556, 584,  556, 584,  
    556, 584,  556, 584,  554, 1674,  554, 584,  534, 606,  556, 584,  
    532, 610,  532, 608,  554, 586,  532, 608,  554, 584,  532, 606,  
    532, 610,  532, 606,  554, 584,  532, 608,  532, 608,  532, 608,  
    532, 1696,  532, 610,  530, 610,  530, 608,  530, 610,  530, 608,  
    532, 608,  534, 606,  534, 606,  564, 576,  590, 548,  594, 546,  
    596, 544,  596, 546,  596, 544,  594, 544,  596, 544,  594, 544,  
    594, 546,  594, 546,  592, 546,  592, 546,  592, 548,  592, 548,  
    592, 550,  590, 548,  590, 550,  588, 550,  590, 550,  588, 554,  
    586, 552,  584, 556,  560, 580,  558, 556,  582, 558,  582, 1644,  
    582, 560,  580, 1646,  582, 558,  580, 560,  580, 560,  580, 560,  
    580, 560,  580, 1648,  578, 1648,  580, 1650,  578, 1650,  576, 562,  
    574, 1654,  574, 1654,  552, 610,  528
]

ac_codes = {
    (24, FanSpeed.LOW, Mode.COOL): [],
    (24, FanSpeed.MEDIUM, Mode.COOL): [],
    (25, FanSpeed.LOW, Mode.COOL): [],
    (25, FanSpeed.MEDIUM, Mode.COOL): [],
    (26, FanSpeed.LOW, Mode.COOL): [],
    (26, FanSpeed.MEDIUM, Mode.COOL): [],
    (25, FanSpeed.LOW, Mode.HEAT): [],
    (25, FanSpeed.MEDIUM, Mode.HEAT): [],
    (26, FanSpeed.LOW, Mode.HEAT): [],
    (26, FanSpeed.MEDIUM, Mode.HEAT): [],
    (27, FanSpeed.LOW, Mode.HEAT): [],
    (27, FanSpeed.MEDIUM, Mode.HEAT): [],
    (28, FanSpeed.LOW, Mode.HEAT): [],
    (28, FanSpeed.MEDIUM, Mode.HEAT): [],
}

# def send_ir(_):
#     player.play(electra_ac_code)
#     print("Trasmission complete.")
def set_debug_pin_high_for_seconds(seconds=5):
    debug_pin.value(1)
    # time.sleep(seconds)
    # debug_pin.value(0)


def handle_button_press():
# def button_press(pin):
    global temp
    global fan
    global off
    global mode
    off = False
    on = False

    if(btnOff.is_pressed()):
        print("Button off pressed")
        off = True
        # player.play(family_ac_off_code)
    elif(btnTempUp.is_pressed()):
        print("Button temp up pressed")
        temp += 1
        on = True
    elif(btnTempDown.is_pressed()):
        print("Button temp down pressed")
        temp -= 1
        on = True
    elif(btnFanLow.is_pressed()):
        print("Button fan low pressed")
        fan = FanSpeed.LOW
        on = True
    elif(btnFanMed.is_pressed()):
        print("Button fan medium pressed")
        fan = FanSpeed.MEDIUM
        on = True
    elif(btnCool.is_pressed()):
        print("Button cool pressed")
        mode = Mode.COOL
        on = True
    elif(btnHeat.is_pressed()):
        print("Button heat pressed")
        mode = Mode.HEAT
        on = True

    if(off == True):
        set_debug_pin_high_for_seconds(5)
        pixel[0] = (0,255,0)
        pixel.write()
        # time.sleep(0.1)
        # pixel[0] = (0,0,0)
        # pixel.write()
        print("AC OFF")
        player.play(family_ac_off_code)
    elif(on == True):
        print("AC ON")
        print(f"Temp: {temp}, Fan: {fan}, Mode: {mode}")
        code = ac_codes.get((temp, fan, mode))
        if code is not None:
            player.play(code)
        else:
            print("No code for this combination")

# btnOff.on_press(button_press)
# btnTempUp.on_press(button_press)
# btnTempDown.on_press(button_press)
# btnFanLow.on_press(button_press)
# btnFanMed.on_press(button_press)
# btnCool.on_press(button_press)
# btnHeat.on_press(button_press)

r = 255
print("Working...")
while True:
    handle_button_press()
    pixel[0] = (r,0,0)
    r = 255 - r
    pixel.write()
    time.sleep(1)
