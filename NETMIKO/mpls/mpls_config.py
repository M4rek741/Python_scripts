#!/usr/bin/env python3
#Tell the system to use Python for this script


#Import the modules you want to call
from netmiko import ConnectHandler
from pprint import pprint
from devices import all_devices

#Configure MPLS on the device
mpls_config_commands = [
    'ip cef', 
    'mpls ip',
    'mpls label range 100 199',
    'interface GigabitEthernet0/0',
    'mpls ip',
]



for device in all_devices:
    device_connect = ConnectHandler(**all_devices[device])

    #accept the connection
    print("successfully connected to " + device)

   # 1. Check the MPLS interfaces before configuration
    mpls_interfaces = device_connect.send_command(
        "show mpls interfaces"
    )
    #show the output of the command
    print(mpls_interfaces)

    #2. Send the MPLS configuration commands
    print("Configuring MPLS on " + device)
    mpls_config_output = device_connect.send_config_set(
        mpls_config_commands
        )

    #3. Double check the device AFTER configuration
    mpls_interfaces_after = device_connect.send_command(
        "show mpls interfaces"
    )
    print(mpls_interfaces_after)

    #disconnect from the device
    device_connect.disconnect()