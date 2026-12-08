import time
import random
from pyftdi.spi import SpiController

NUM_LEDS = 18

# FT232H
spi = SpiController()
spi.configure('ftdi://ftdi:232h:1:10/1') # 16 = HEX 10

led = spi.get_port(cs=0, freq=3.333E6, mode=0)


def encode_byte(value):
    nibbles = []

    for bit in range(7, -1, -1):
        nibbles.append(0xE if value & (1 << bit) else 0x8)

    return bytes(
        (nibbles[i] << 4) | nibbles[i + 1]
        for i in range(0, 8, 2)
    )


def set_leds(colors):
    data = bytearray()

    for r, g, b in colors:
        for value in (g, r, b):
            data.extend(encode_byte(value))

    led.write(data)

    # RESET
    led.write(bytes(128))


def fade_effect():
    # Kõik LED-id alguses kustus
    colors = [(0, 0, 0)] * NUM_LEDS
    set_leds(colors)

    while True:
        # Juhuslik LED
        index = random.randrange(NUM_LEDS)

        # Juhuslik värv
        target = (
            random.randint(50, 255),
            random.randint(50, 255),
            random.randint(50, 255)
        )

        # Aeglane süttimine
        for brightness in range(0, 256, 5):
            factor = brightness / 255

            colors[index] = tuple(
                int(c * factor) for c in target
            )

            set_leds(colors)
            time.sleep(0.04)

        # Aeglane kustumine
        for brightness in range(255, -1, -5):
            factor = brightness / 255

            colors[index] = tuple(
                int(c * factor) for c in target
            )

            set_leds(colors)
            time.sleep(0.04)

        # LED kustus täielikult
        colors[index] = (0, 0, 0)


try:
    fade_effect()

except KeyboardInterrupt:
    print("LED efekt peatatud.")

finally:
    set_leds([(0, 0, 0)] * NUM_LEDS)
    spi.terminate()