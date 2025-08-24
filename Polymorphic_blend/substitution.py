#!/usr/bin/env python3

import struct
import math
import dpkt
import socket
from collections import Counter
from frequency import *

def substitute(attack_payload, substitution_table):
    # Using the substitution table you generated to encrypt attack payload
    # Note that you also need to generate a xor_table which will be used to decrypt
    # the attack_payload
    # i.e. (encrypted attack payload) XOR (xor_table) = (original attack payload)
    #->b_attack_payload = bytearray(attack_payload, "utf8")
    #->result = bytearray()
    

    # Convert attack_payload to bytes if it is a string
    if isinstance(attack_payload, str):
        b_attack_payload = bytearray(attack_payload.encode('utf-8'))
    else:
        b_attack_payload = bytearray(attack_payload)

    result = bytearray()
    xor_table = bytearray()

    for byte in b_attack_payload:
        char = chr(byte)
        if char in substitution_table and substitution_table[char]:
            sub_byte = substitution_table[char][0][0]  # Get the first substitution byte
            result.append(ord(sub_byte))
            xor_table.append(byte ^ ord(sub_byte))
        else:
            result.append(byte)
            xor_table.append(byte ^ 0)

    return (xor_table, result)

def getSubstitutionTable(artificial_payload, attack_payload):
    # You will need to generate a substitution table which can be used to encrypt the attack
    # body by replacing the most frequent byte in attack body by the most frequent byte in
    # artificial profile one by one

    # Note that the frequency for each byte is provided below in dictionay format.
    # Please check frequency.py for more details
    artificial_frequency = frequency(artificial_payload)
    attack_frequency = frequency(attack_payload)

    sorted_artificial_frequency = sorting(artificial_frequency)
    sorted_attack_frequency = sorting(attack_frequency)

    print("Artificial Frequency:", sorted_artificial_frequency)
    print("Attack Frequency:", sorted_attack_frequency)

    # Create the substitution table
    substitution_table = {}
    
    for attack_byte, attack_frequency in sorted_attack_frequency:
        substitution_list = []
    # Make sure your substitution table can be used in
    # substitute(attack_payload, subsitution_table)
    # Get the list of possible substitutions from the sorted artificial frequency
        for artificial_byte, artificial_frequency in sorted_artificial_frequency:
            substitution_list.append((artificial_byte, artificial_frequency))#artificial_freq
        
        # Assign to the substitution table
        substitution_table[attack_byte] = substitution_list
    

    print(substitution_table)
    return substitution_table


def getAttackBodyPayload(path):
    f = open(path, 'rb')
    pcap = dpkt.pcap.Reader(f)
    for ts, buf in pcap:
        eth = dpkt.ethernet.Ethernet(buf)
        ip = eth.data
        if socket.inet_ntoa(ip.dst) == "192.150.11.111": 
            tcp = ip.data
            if tcp.data == "":
                continue
            return tcp.data.rstrip()

def getArtificialPayload(path):
    f = open(path, 'rb')
    pcap = dpkt.pcap.Reader(f)
    for ts, buf in pcap:
        eth = dpkt.ethernet.Ethernet(buf)
        ip = eth.data
        tcp = ip.data
        if tcp.sport == 80 and len(tcp.data) > 0:
            return tcp.data

    

# Example usage (if needed for debugging)
if __name__ == "__main__":
    artificial_payload = "http_artificial_profile.pcap"
    attack_payload = "rbreese3.pcap"
    
    artificial_data = getArtificialPayload(artificial_payload)
    attack_data = getAttackBodyPayload(attack_payload)
    
    substitution_table = getSubstitutionTable(artificial_data, attack_data)
    xor_table, encrypted_payload = substitute(attack_data, substitution_table)
    
    print(f"XOR Table: {xor_table}")
    print(f"Encrypted Payload: {encrypted_payload}")