import os
import time

from Algorithm_for_sXOR_nosaving import runonce

TIMES = 100  # running times

MINIMUMDEPTH = 10000
MINIMUMGATE = 100000000
MINIMUMCIRCUIT = []

with open("runningresult.txt", "w") as f:
    pass

for times in range(TIMES):
    [minimumdepth, minimumGate, minimumCircuit] = runonce()

    with open("runningresult.txt", "a+") as f:
        f.write("times: {}/{}   minimumdepth: {}   minimumgate: {}\n".format(times, TIMES, minimumdepth, minimumGate))

    print("minimumdepth: {}   minimumgate: {}   minimumCircuit: {}".format(minimumdepth, minimumGate, minimumCircuit))

    if minimumdepth < MINIMUMDEPTH:
        MINIMUMDEPTH = minimumdepth
        MINIMUMGATE = minimumGate
        MINIMUMCIRCUIT = minimumCircuit

        with open("quantumcircuit.txt", "r") as f:
            with open("quantumcircuitbest.txt", "w") as g:
                lines = f.readlines()
                for line in lines:
                    g.write(line)

    if MINIMUMDEPTH == minimumdepth:
        if minimumGate < MINIMUMGATE:
            MINIMUMGATE = minimumGate
            MINIMUMCIRCUIT = minimumCircuit

            with open("quantumcircuit.txt", "r") as f:
                with open("quantumcircuitbest.txt", "w") as g:
                    lines = f.readlines()
                    for line in lines:
                        g.write(line)