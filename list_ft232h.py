import usb.core
import usb.util

devices = usb.core.find(
    find_all=True,
    idVendor=0x0403,
    idProduct=0x6014
)

for i, dev in enumerate(devices):
    print(f"\nFT232H #{i + 1}")
    print(f"Bus: {dev.bus}")
    print(f"Device: {dev.address}")

    for name, index in [
        ("Manufacturer", dev.iManufacturer),
        ("Product", dev.iProduct),
        ("Serial", dev.iSerialNumber)
    ]:
        try:
            print(f"{name}: {usb.util.get_string(dev, index)}")
        except Exception:
            print(f"{name}: unavailable")

    print(f"USB path: {dev.bus}-{dev.address}")