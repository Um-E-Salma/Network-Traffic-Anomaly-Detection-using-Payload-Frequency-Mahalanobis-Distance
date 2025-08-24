import struct
import math
import random
from frequency import *
from collections import Counter

def padding(artificial_payload, raw_payload):
    #padding = ""
    
    # Get frequency of raw_payload and artificial profile payload
    artificial_frequency = frequency(artificial_payload)
    raw_payload_frequency = frequency(raw_payload)

    # To simplify padding, you only need to find the maximum frequency difference for each
    # byte in raw_payload and artificial_payload, and pad that byte at the end of the
    # raw_payload. 
    # Note: only consider the differences when artificial profile has higher frequency.


    # Depending upon the difference, call raw_payload.append

    # Calculate padding needed for each byte
    
    padding_bytes = []

    # Calculate padding needed for each byte
    for byte, art_freq in artificial_frequency.items():
        raw_freq = raw_payload_frequency.get(byte, 0)
        # If the artificial profile has a higher frequency for this byte
        if art_freq > raw_freq:
            # Calculate how many bytes to add
            diff = int((art_freq - raw_freq) * len(artificial_payload))
            # Ensure diff is not negative and byte is converted to integer ASCII value
            if diff > 0:
                padding_bytes.extend([ord(byte)] * diff)

    # Convert raw_payload to bytearray if it's not already
    if isinstance(raw_payload, str):
        raw_payload = bytearray(raw_payload.encode('utf-8'))
    elif not isinstance(raw_payload, bytearray):
        raw_payload = bytearray(raw_payload)

    # Append padding to the raw_payload
    raw_payload.extend(padding_bytes)

    return raw_payload











