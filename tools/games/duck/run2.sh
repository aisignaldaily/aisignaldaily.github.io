# build stages (slow motion, B) and the before/after wipe (slow motion, D)
export HD=qwantani_sunset_puresky WS=2.4 EX=.92 MB=4 DV=.85 DH=.53 STEP=.667
export SHOT=B T0=48.6
OR=7 K0=0 K1=26 python3 duck.py wire r/S1 0 82 1 50 12
OR=15 K0=26 K1=52 python3 duck.py clay r/S2 0 82 1 50 6
OR=15 K0=52 K1=76 python3 duck.py color r/S3 0 82 1 50 8
OR=15 K0=76 K1=120 python3 duck.py real r/S4 0 82 1 50 8
export SHOT=D T0=14.4
OR=15 K0=0 K1=56 python3 duck.py clay r/DK 28 86 1 50 6
OR=15 K0=32 K1=84 python3 duck.py real r/DR 28 86 1 50 8
