from pyftdi.ftdi import Ftdi

devices = Ftdi.list_devices()

for device in devices:
    print(device)