#!/bin/sh
hostname EDGE-01
ip link set eth0 up
ip addr replace 192.168.10.194/27 dev eth0
ip route replace default via 192.168.10.193
