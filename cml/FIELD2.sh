#!/bin/sh
hostname FIELD2
ip link set eth0 up
ip addr replace 192.168.10.74/26 dev eth0
ip route replace default via 192.168.10.65
