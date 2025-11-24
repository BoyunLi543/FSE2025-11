# *encoding=utf-8
import os
import random
import math
import copy
import time

from BasicAlgorithmsxor import getGraph


MINNUMBER = 1000000

def runonce():
    MATRIX = []
    with open('matrix.txt', 'r') as f:
        line = f.readline().replace('\n', '')
        length = len(line)

        while line:
            num = []
            for i in range(0, length):
                num.append(int(line[i]))
            MATRIX.append(num)
            line = f.readline()

    ROW = len(MATRIX)
    COLUMN = len(MATRIX[0])
    LOW_BOUND = -1
    NEW_BOUND = -1
    UPP_BOUND = -1
    DEPTH_DQC = -1
    DEPTH_DQX = -1

    MATRIX1 = [[0 for i in range(ROW)] for j in range(COLUMN)]
    for row in range(ROW):
        line = MATRIX[row]
        for column in range(COLUMN):
            if line[column] == 1:
                MATRIX1[column][row] = 1

    maxhamming = 0
    for row in MATRIX1:
        thishamming = row.count(1)
        if thishamming > maxhamming:
            maxhamming = thishamming
    num1 = math.log(maxhamming, 2)
    num1 = math.ceil(num1)
    DEPTH_DQC = num1
    maxhamming = 0
    for row in MATRIX:
        thishamming = row.count(1)
        if thishamming > maxhamming:
            maxhamming = thishamming
    num2 = math.log(maxhamming, 2)
    num2 = math.ceil(num2)
    DEPTH_DQX = num2
    num = num1 + num2
    NEW_BOUND = num

    [minimumdepth, minimumGate, minimumCircuit] = getGraph(MATRIX, MATRIX1, ROW, COLUMN, DEPTH_DQC, DEPTH_DQX)
    return [minimumdepth, minimumGate, minimumCircuit]

if __name__ == "__main__":
    runonce()