# The smoke alarm names its price before the 3:07 chirp: one 9V battery,
# or nobody in the house sleeps through Christmas morning.
import os

LINE = 'To: Dad, from the smoke alarm: this 9V battery is a hostage exchange. I stop chirping at 3:07. Sleep is the ransom.'

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as handle:
    handle.write(LINE + '\n')
