import sys
import time

def run_lyric () :
    lyric = [
        ("Ha-ha-ha", 0.2),
        ("Pelukan yang hangat menjadi bayangan", 0.08),
        ("So ASU", 0.2),
        ("Waktu ditinggalin ku gamau kalah", 0.08),
        ("Walau ku ngeselin aku gapernah salah", 0.08),
        ("Pas aku nungguin kau bilang kau lelah", 0.08),
        ("Pas aku pastiin kamu malah meludah", 0.08),
        ("Huuu-ha-ha-ha", 0.2),
        ("Semua didebatin kok ga mau", 0.08),
    ]
    
    delay = [1.0, 0.09, 1.0, 1.0, 1.0, 1.0, 1.0, 0.09, 1.0]
    print("\n==So ASU - Naykilla==")
    time.sleep(1)
    for i, (music_line, delay_character) in enumerate(lyric):
        for character in music_line:
            print(character, end='')
            sys.stdout.flush()
            time.sleep(delay_character)
        time.sleep(delay[i])
        print('')
    print("// Code by Apuww")
    
run_lyric()                                                         