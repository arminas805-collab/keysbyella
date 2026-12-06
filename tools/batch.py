import sys, os, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
OUT = '/home/claude/keysbyella'
PLAN = [('joy_scale', '35_xmas_tut_joy-to-the-world-scale.mp4'), ('canon_left_hand', '36_tut_canon-in-d-left-hand.mp4'),
        ('deck_halls', '37_xmas_tut_deck-the-halls.mp4'), ('jingle_jazz', '38_xmas_tut_jingle-bells-jazz.mp4'),
        ('silent_night', '39_xmas_tut_silent-night-full.mp4'), ('rising_sun', '40_tut_rising-sun-chords.mp4'),
        ('campfire', '41_tut_campfire-3-chords.mp4'), ('sad_pop', '42_tut_saddest-4-chords.mp4'),
        ('fur_elise_rh', '43_tut_fur-elise-right-hand.mp4'), ('jingle_both', '44_xmas_tut_jingle-bells-both-hands.mp4'),
        ('andalusian', '45_tut_andalusian-chords.mp4'), ('royal_road', '46_tut_royal-road-chords.mp4'), ('canon_in_c', '47_tut_canon-in-c-white-keys.mp4'),
        ('sad_pop_dm', '48_tut_saddest-4-chords-d-minor.mp4'), ('canon_in_g', '49_tut_canon-in-g.mp4'), ('andalusian_dm', '50_tut_andalusian-d-minor.mp4'),
        ('royal_road_g', '51_tut_royal-road-in-g.mp4'), ('campfire_g', '52_tut_campfire-3-chords-in-g.mp4'), ('sad_pop_em', '53_tut_saddest-4-chords-e-minor.mp4'),
        ('canon_in_f', '54_tut_canon-in-f.mp4'), ('campfire_d', '55_tut_folk-3-chords-in-d.mp4'), ('bach_prelude', '56_tut_bach-prelude-in-c.mp4')]
import month
PLAN = PLAN + month.PLAN
if __name__ == '__main__':
    only = sys.argv[1:]
    for name, fn in PLAN:
        if only and name not in only: continue
        if os.path.exists(f'{OUT}/{fn}') and not only:
            continue
        t = time.time()
        subprocess.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'make.py'), name, f'{OUT}/{fn}'])
        print(fn, round(time.time() - t), 's', flush=True)
