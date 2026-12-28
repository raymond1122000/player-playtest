"""Compute a scoped score from six evidence-backed ratings."""
import argparse
from decimal import Decimal, ROUND_HALF_UP

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--loop', action='store_true', help='completed a core loop')
    p.add_argument('--contrast', action='store_true', help='played contrasting sequence')
    p.add_argument('ratings', nargs=6, choices=['-'] + list(map(str, range(1,11))),
                   help='loop agency clarity pace feedback pull, dash for untested')
    a = p.parse_args()
    pairs = [(int(v), w) for v,w in zip(a.ratings,(30,20,15,15,10,10)) if v!='-']
    weight = sum(w for v,w in pairs)
    print(f'Coverage {weight}%')
    if weight < 75 or '-' in a.ratings[:2] or not (a.loop and a.contrast):
        print('No overall score. Require loop, contrast, both core ratings and 75% coverage.')
        return
    value = Decimal(sum(v*w for v,w in pairs))/weight
    print(value.quantize(Decimal('0.1'),rounding=ROUND_HALF_UP), '/ 10')

if __name__ == '__main__':
    main()
