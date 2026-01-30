device_active = "off"
tempreature = 20
if device_active == "active":
    if(tempreature > 35 or tempreature == 35):
        print("your device is in danger condition please turn of the device")
    else:
        print("no need to worries you can run the device")
else:
    print('your device is off please turn on')