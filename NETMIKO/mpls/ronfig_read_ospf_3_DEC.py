#Tell the system to use Python for this script
#!/usr/bin/env python3

##import the modules you want to call
from netmiko import ConnectHandler
from pprint import pprint
from devices import all_devices

for device in all_devices:
    device_connect = ConnectHandler(**all_devices[device])

    #accept the conection
    pprint("succesfully connected to " + device)

    #send the command "show ip ospf neighbor"
    ospf_brief = device_connect.send_command("show ip ospf neighbor")
    
    #show the output of the command
    pprint(ospf_brief)

    #disconnect from the device
    device_connect.disconnect()
