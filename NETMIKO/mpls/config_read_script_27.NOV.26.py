#Tell the system to use Python 3.12 interpreter
#!/usr/bin/env python3.12

#Import the modules you want to call
from netmiko import ConnectHandler
from pprint import pprint

#Defining the device connection parameters
R1 = {
    'device_type': 'cisco_ios',
    'host': '192.168.255.10',
    'username': 'cisco',
    'password': 'cisco',
}

all_devices = [R1]

#Connect to the device with Netmiko.
for device in all_devices:
    device_connect = ConnectHandler(**device)

    #Accept the connection
    pprint("Succesfully connected")

    #Send the command "show ip interface brief"
    show_interfaces_output = device_connect.send_command('show ip interface brief')

    #Print the output to the screen:
    pprint(show_interfaces_output)

    #Disconnect the session:
    device_connect.disconnect()



#THE SAME BUT IN ANSIBLE:
[routers]
R1 ansible_host=192.168.255.10

[routers:vars]
ansible_connection=ansible.netcommon.network_cli
ansible_network_os=cisco.ios.ios
ansible_user=cisco
ansible_network_cli_ssh_type=paramiko

---
- name: Collect interface information from Cisco routers

  hosts: routers
  gather_facts: false

  tasks:

    - name: Execute show ip interface brief
      cisco.ios.ios_command:
        commands:
          - show ip interface brief
      register: show_interfaces_output

    - name: Display interface information
      ansible.builtin.debug:
        var: show_interfaces_output.stdout[0]