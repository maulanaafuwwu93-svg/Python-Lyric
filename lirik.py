import sys
import time

def run_lyric () :
    lyric = [
        ("Nggih pun kersane, dhuh, Kang mas", 0.1),
        ("Aku lila lan legowo", 0.1),
        ("Ora popo aku mbok duakno", 0.2),
        ("Nglilakno roso tresnoku", 0.1),
        ("Ngoyak o tresno anyarmu", 0.1),
        ("Ojo bali koyo wingi", 0.2),
        ("Aku wes ra sudi", 0.1),
    ]
    
    delay = [1.0, 1.5, 3.0, 1.5, 1.5, 0.07, 2.0]
    print("\n==Raiso Ngapusi - Tekomlaku==")
    time.sleep(4)
    for i, (music_line, delay_character) in enumerate(lyric):
        for character in music_line:
            print(character, end='')
            sys.stdout.flush()
            time.sleep(delay_character)
        time.sleep(delay[i])
        print('')
    print("// Code by Apuww")
    
run_lyric()                                                         