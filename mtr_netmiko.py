#!/usr/bin/python3

#What libraries should I import ?
from netmiko import ConnectHandler

#SC list:
Scrubbing_Centers = [
    
    "gwsh lmon.sech-akl5.prolexic.com.akadns.net",
    "gwsh lmon.sech-ams.prolexic.com.akadns.net",
    "gwsh lmon.sech-ams5.prolexic.com.akadns.net",
    "gwsh lmon.sech-bom5.prolexic.com.akadns.net",
    "gwsh lmon.sech-dfw.prolexic.com.akadns.net",
    "gwsh lmon.sech-dfw5.prolexic.com.akadns.net",
    "gwsh lmon.sech-dxb5.prolexic.com.akadns.net",
    "gwsh lmon.sech-fra5.prolexic.com.akadns.net",
    "gwsh lmon.sech-fra6.prolexic.com.akadns.net",
    "gwsh lmon.sech-gru.prolexic.com.akadns.net",
    "gwsh lmon.sech-gru5.prolexic.com.akadns.net",
    "gwsh lmon.sech-hkg2.prolexic.com.akadns.net",
    "gwsh lmon.sech-hkg5.prolexic.com.akadns.net",
    "gwsh lmon.sech-iad2.prolexic.com.akadns.net",
    "gwsh lmon.sech-iad6.prolexic.com.akadns.net",
    "gwsh lmon.sech-jed5.prolexic.com.akadns.net",
    "gwsh lmon.sech-lax.prolexic.com.akadns.net",
    "gwsh lmon.sech-lax5.prolexic.com.akadns.net",
    "gwsh lmon.sech-lga.prolexic.com.akadns.net",
    "gwsh lmon.sech-lga5.prolexic.com.akadns.net",
    "gwsh lmon.sech-lon2.prolexic.com.akadns.net",
    "gwsh lmon.sech-lon5.prolexic.com.akadns.net",
    "gwsh lmon.sech-lon6.prolexic.com.akadns.net",
    "gwsh lmon.sech-maa5.prolexic.com.akadns.net",
    "gwsh lmon.sech-mad5.prolexic.com.akadns.net",
    "gwsh lmon.sech-mel.prolexic.com.akadns.net",
    "gwsh lmon.sech-mel5.prolexic.com.akadns.net",
    "gwsh lmon.sech-mia4.prolexic.com.akadns.net",
    "gwsh lmon.sech-mia5.prolexic.com.akadns.net",
    "gwsh lmon.sech-mil5.prolexic.com.akadns.net",
    "gwsh lmon.sech-ord5.prolexic.com.akadns.net",
    "gwsh lmon.sech-osa.prolexic.com.akadns.net",
    "gwsh lmon.sech-osa5.prolexic.com.akadns.net",
    "gwsh lmon.sech-par.prolexic.com.akadns.net",
    "gwsh lmon.sech-par5.prolexic.com.akadns.net",
    "gwsh lmon.sech-qro5.prolexic.com.akadns.net",
    "gwsh lmon.sech-rio5.prolexic.com.akadns.net",
    "gwsh lmon.sech-sea5.prolexic.com.akadns.net",
    "gwsh lmon.sech-sin.prolexic.com.akadns.net",
    "gwsh lmon.sech-sin5.prolexic.com.akadns.net",
    "gwsh lmon.sech-sjc2.prolexic.com.akadns.net",
    "gwsh lmon.sech-sjc5.prolexic.com.akadns.net",
    "gwsh lmon.sech-sto.prolexic.com.akadns.net",
    "gwsh lmon.sech-sto5.prolexic.com.akadns.net",
    "gwsh lmon.sech-syd3.prolexic.com.akadns.net",
    "gwsh lmon.sech-syd5.prolexic.com.akadns.net",
    "gwsh lmon.sech-tyo2.prolexic.com.akadns.net",
    "gwsh lmon.sech-tyo5.prolexic.com.akadns.net",
    "gwsh lmon.sech-vie.prolexic.com.akadns.net",
    "gwsh lmon.sech-vie5.prolexic.com.akadns.net",
    "gwsh lmon.sech-ymq5.prolexic.com.akadns.net",
    "gwsh lmon.sech-yto5.prolexic.com.akadns.net",
    "gwsh lmon.sech-zrh5.prolexic.com.akadns.net",

]

for f in Scrubbing_Centers:
    net_connect = ConnectHandler(**Scrubbing_Centers)
    output = net_connect.send_command('mtr -rwbz -c10 193.120.42.70')
    print (output)










#Commands to automate:
#mtr -rwbz -c10 193.120.42.70
#tcpdump -ttttnni bond1 net <prefix> -c25

#Notes:

import getpass
import sys
import telnetlib

user = input("Enter your telnet username: ")
password = getpass.getpass()

for n in range(73,76):
    HOST = "192.168.122." + str(n)
    tn = telnetlib.Telnet(HOST)

    tn.read_until(b"Username: ")
    tn.write(user.encode('ascii') + b"\n")
    if password:
        tn.read_until(b"Password: ")
        tn.write(password.encode('ascii') + b"\n")


    tn.write(b"enable\n")
    tn.write(b"cisco\n")
    tn.write(b"conf t\n")

    for n in range(2,10):
        
        tn.write( str.encode("vlan " + str(n) + "\n") )
        tn.write( str.encode("name Python_VLAN_" + str(n) + "\n") )

    tn.write(b"end\n")
    tn.write(b"exit\n")
    print(tn.read_all().decode('ascii'))


  