from machine import Pin
from ir_tx import Raw

# Initialize the Raw transmitter
# 'pin' is your specific GPIO, 'freq' is carrier freq (commonly 38000Hz)
tx = Raw(Pin(23, Pin.OUT), freq=38000)
rx = Raw(Pin(22, Pin.IN), freq=38000)

# Define your raw IR timings in microseconds (positive = pulse, negative = space)
raw_timings = [9000, -4500, 600, -560, 600, -1690, 600, -560]

# Send the raw array
tx.send(raw_timings)

import time
from machine import Pin
from ir_tx import Player


# GP15 is on the outer edge, right next to a GND pin
ir_pin = Pin(15, Pin.OUT, value=0)
ir_player = Player(ir_pin, 38_000, True, 250)

time.sleep(1)
# Your Electra AC raw timings array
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

# electra_ac_code = [
#     9000, 4500, 560, 1690, 560]
print("Blasting Electra AC code sequence...")
ir_player.play(electra_ac_code)
# # Add a tiny delay to allow the background PIO hardware to finish pulsing
time.sleep(5)
# print("Transmission complete.")





# # import machine, neopixel, time
# # pixel_pin = 16
# # pixel = neopixel.NeoPixel(machine.Pin(pixel_pin), 1)
# # while True:
# #     pixel[0] = (255,0,0)
# #     pixel.write()
# #     time.sleep(1)
# #     pixel[0] = (0,255,0)
# #     pixel.write()
# #     time.sleep(1)
# #     pixel[0] = (0,0,255)
# #     pixel.write()
# #     time.sleep(1)
# # # # Define the WS2812 PIO program
# # # @rp2.asm_pio(sideset_init=rp2.PIO.OUT_LOW, out_shiftdir=rp2.PIO.SHIFT_LEFT, autopull=True, pull_thresh=24)
# # # def ws2812():
# # #     T1 = 2
# # #     T2 = 5
# # #     T3 = 3
# # #     wrap_target()
# # #     label("bitloop")
# # #     out(x, 1)               .side(0)    [T3 - 1]
# # #     jmp(not_x, "do_zero")   .side(1)    [T1 - 1]
# # #     jmp("bitloop")          .side(1)    [T2 - 1]
# # #     label("do_zero")
# # #     nop()                   .side(0)    [T2 - 1]
# # #     wrap()

# # # # Configure state machine on GPIO 16 (where the onboard LED sits)
# # # sm = rp2.StateMachine(0, ws2812, freq=8_000_000, sideset_base=Pin(16))
# # # sm.active(1)

# # # # Color data formatted as 24-bit GRB (Green, Red, Blue)
# # # # Keep brightness low (max 255) to avoid drawing too much current
# # # RED = (0 << 16) | (50 << 8) | 0
# # # OFF = 0

# # # while True:
# # #     sm.put(RED) # Turn LED Red
# # #     time.sleep(0.5)
# # #     sm.put(OFF) # Turn LED Off
# # #     time.sleep(0.5)
