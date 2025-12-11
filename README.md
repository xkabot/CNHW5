# Mininet HW 5

## Overview
This project establishes 3 LANs with 2 hosts each as desinged in the pdf hw5cnpart1. Each LAN has its own router that connects to the other subnets. There are 5 hosts h0-h5 inclusive in this with 2 hosts per subnet and 3 routers/switches total, one for each subnet respectively. 

## Features 
Ping and traceroute within mininets framework to test LANs and hosts connections to other LANs not in its subnetwork. 

## Files within this project 
```
- layer3_network_code.py - Main mininet network script
- requirements.txt - Python dependencies
- README.md - This file
- hw5cnpart1.pdf - Network design documentation
- revisions.txt - Git commit history
```

## Requirements 
1. Python 3.10
2. Linux enviornment / Ubuntu 22.04+

## For Documentation 
1. Sphinx 
2. sphinx-rtd-theme

## Installation 
1. Download and open the zip in the linux enviornment 
2. sudo apt install python3 python3-venv python3-pip
3. pip install -r requirements.txt
Note: Mininet already installed in the package 

## Usage 

### To run the mininet client 
```sudo python3 layer3_network_code.py```

### To run the pingall all when in the mininet bash 
``` pingall ```

### to ping one host to another or router (-c specifies # of packets)
```h1 ping -c 3 h4```
```h0 ping -c 1 h3```

### To run the traceroute command 
```h0 traceroute 20.10.172.129```
```h1 traceroute h2```

## Author 
Andrew Isaacson / aci4835@rit.edu 