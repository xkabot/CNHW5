from mininet.net import Mininet
from mininet.node import OVSKernelSwitch
from mininet.cli import CLI
import time

def main():
    """
    Layer 3 Network Simulation

    This creates a mininet network with three LANs (A, B, C),
    with two hosts and a switch/router per LAN. The routers are interconnected
    to enable inter-LAN communication.

    Network Design:
    - LAN A: 20.10.172.64/26
    - LAN B: 20.10.172.128/25
    - LAN C: 20.10.172.32/27
    """
    # setup the mininet 
    net = Mininet(switch=OVSKernelSwitch, controller=None)

    # LAN A with net address 20.10.172.64/26
    switch_A = net.addSwitch('s1')
    # LAN B with net address 20.10.172.128/25
    switch_B = net.addSwitch('s2')
    # LAN C with net address 20.10.172.32/27
    switch_C = net.addSwitch('s3')

    # add the 2 hosts to the switch A
    h0 = net.addHost("h0", ip="20.10.172.65/26")
    h1 = net.addHost("h1", ip="20.10.172.66/26")
    net.addLink(h0, switch_A)
    net.addLink(h1, switch_A)

    # add the 2 hosts to the switch B
    h2 = net.addHost("h2", ip="20.10.172.129/25")
    h3 = net.addHost("h3", ip="20.10.172.130/25")
    net.addLink(h2, switch_B)
    net.addLink(h3, switch_B)

    # add the 2 hosts to the switch C
    h4 = net.addHost("h4", ip="20.10.172.33/27")
    h5 = net.addHost("h5", ip="20.10.172.34/27")
    net.addLink(h4, switch_C)
    net.addLink(h5, switch_C)

    # setup the router and connect to switch
    router1 = net.addHost("r1", ip="20.10.172.67/26")
    net.addLink(router1, switch_A)

    # set router for switch B
    router2 = net.addHost("r2", ip="20.10.172.131/26")
    net.addLink(router2, switch_B)

    # set router to switch C
    router3 = net.addHost("r3", ip="20.10.172.35/26")
    net.addLink(router3, switch_C)

    # connect routers to each other 
    net.addLink(router1, router2)
    net.addLink(router1, router3)
    net.addLink(router2, router3)

    # start new, run cli and then stop 
    net.start()

    # set switches to standalone mode so they work without a controller
    for switch in ['s1', 's2', 's3']:
        net.get(switch).cmd('ovs-vsctl set-fail-mode ' + switch + ' standalone')

    time.sleep(1)

    # get the routers once we startup the network
    router1 = net.get("r1")
    router2 = net.get("r2")
    router3 = net.get("r3")

    # set links for r1 to lan a /r2/r3 using next available ip
    router1.cmd('ifconfig r1-eth0 20.10.172.67/26')  
    router1.cmd('ifconfig r1-eth1 20.10.100.1/30')   
    router1.cmd('ifconfig r1-eth2 20.10.100.5/30')  

    # set links for r2  using next available ip
    router2.cmd('ifconfig r2-eth0 20.10.172.131/25')  
    router2.cmd('ifconfig r2-eth1 20.10.100.2/30')   
    router2.cmd('ifconfig r2-eth2 20.10.100.9/30')  

    # set links for r3 using next available ip
    router3.cmd('ifconfig r3-eth0 20.10.172.35/27')  
    router3.cmd('ifconfig r3-eth1 20.10.100.6/30')   
    router3.cmd('ifconfig r3-eth2 20.10.100.10/30')  

    # enable ip routing
    router1.cmd('sysctl -w net.ipv4.ip_forward=1')
    router2.cmd('sysctl -w net.ipv4.ip_forward=1')
    router3.cmd('sysctl -w net.ipv4.ip_forward=1')

    # add routes to hosts for gateways
    net.get('h0').cmd('route add default gw 20.10.172.67')
    net.get('h1').cmd('route add default gw 20.10.172.67')
    net.get('h2').cmd('route add default gw 20.10.172.131')
    net.get('h3').cmd('route add default gw 20.10.172.131')
    net.get('h4').cmd('route add default gw 20.10.172.35')
    net.get('h5').cmd('route add default gw 20.10.172.35')

    # router1 routes
    router1.cmd('route add -net 20.10.172.128 netmask 255.255.255.128 gw 20.10.100.2')  # to LAN B
    router1.cmd('route add -net 20.10.172.32 netmask 255.255.255.224 gw 20.10.100.6')   # to LAN C

    # router2 routes
    router2.cmd('route add -net 20.10.172.64 netmask 255.255.255.192 gw 20.10.100.1')   # to LAN A
    router2.cmd('route add -net 20.10.172.32 netmask 255.255.255.224 gw 20.10.100.10')  # to LAN C

    # router3 routes
    router3.cmd('route add -net 20.10.172.64 netmask 255.255.255.192 gw 20.10.100.5')   # to LAN A
    router3.cmd('route add -net 20.10.172.128 netmask 255.255.255.128 gw 20.10.100.9')  # to LAN B

    # router to router connections 
    router1.cmd('route add -net 20.10.100.8 netmask 255.255.255.252 gw 20.10.100.2')   
    router2.cmd('route add -net 20.10.100.4 netmask 255.255.255.252 gw 20.10.100.1')    
    router3.cmd('route add -net 20.10.100.0 netmask 255.255.255.252 gw 20.10.100.5')

    CLI(net)
    net.stop()

if __name__=="__main__":
    main()