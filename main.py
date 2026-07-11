from machine import Pin, Timer
from ir_tx import Player
import time
# from ir_rx.acquire import test
from sys import platform
import machine

from button_helper import Button

print("Starting button test")

btnOff = Button(13)
btnTempUp = Button(12)
btnTempDown = Button(11)
btnFanLow = Button(10)
btnFanMed = Button(9)
btnCool = Button(8)
btnHeat = Button(7)

# One RP2040 Zero can do both TX and RX on separate GPIOs.
# Change these pins as needed for your hardware.
# tx_pin = Pin(15, Pin.OUT, value=0)
# rx_pin = Pin(14, Pin.IN)

# player = Player(tx_pin, 38_000, False, 250)

electra_ac_code = [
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

# def send_ir(_):
#     player.play(electra_ac_code)
#     print("Trasmission complete.")

pressed = False
def button_press(pin):
    global pressed
    pressed = True
    if(pin == btnOff.pin):
        print("Button off pressed")
    elif(pin == btnTempUp.pin):
        print("Button temp up pressed")
    elif(pin == btnTempDown.pin):
        print("Button temp down pressed")
    elif(pin == btnFanLow.pin):
        print("Button fan low pressed")
    elif(pin == btnFanMed.pin):
        print("Button fan medium pressed")
    elif(pin == btnCool.pin):
        print("Button cool pressed")
    elif(pin == btnHeat.pin):
        print("Button heat pressed")
    # send_ir(pin)

btnOff.on_press(button_press)
btnTempUp.on_press(button_press)
btnTempDown.on_press(button_press)
btnFanLow.on_press(button_press)
btnFanMed.on_press(button_press)
btnCool.on_press(button_press)
btnHeat.on_press(button_press)

print("Done")
while True:
    if pressed:
        print("Sending IR code...")
        # player.play(electra_ac_code)
        pressed = False
    time.sleep(1)
