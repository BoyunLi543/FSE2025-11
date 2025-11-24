# matrix.txt for matrix
# quantumcircuit.txt for the quantum circuit
import copy
import re

def check(NumberBase=32, TargetLine=32, PRINT=0):

    NUMBER = 0
    matrixHamming = dict()
    NodeHamming = dict()
    for i in range(NumberBase):
        NodeHamming[str(i)] = [str(i)]
    with open("matrix.txt", 'r') as f:
        lines = f.readlines()
        for line in lines:
            thislist = []
            line = line.replace("\n", "")
            for ele in range(NumberBase):
                if line[ele] == "1":
                    thislist.append(str(ele))
            matrixHamming[str(NUMBER)] = copy.deepcopy(thislist)
            matrixHamming[str(NUMBER)].sort()
            NUMBER += 1

    with open("quantumcircuit.txt", 'r') as f:
        lines = f.readlines()
        for line in lines:
            line = line.replace("\n", "")
            num = re.findall('\d+', line)
            targetnode = num[0]
            basenode = num[1]
            if targetnode not in NodeHamming.keys():
                NodeHamming[targetnode] = []
            baseHamming = NodeHamming[basenode]
            targetHamming = NodeHamming[targetnode]

            for ele in baseHamming:
                if ele in targetHamming:
                    targetHamming.remove(ele)
                else:
                    targetHamming.append(ele)
            NodeHamming[targetnode] = copy.deepcopy(targetHamming)
            NodeHamming[targetnode].sort()

    NUMBER_SECCESS = 0
    set_SUCCESS = []
    for key in matrixHamming.keys():
        SUCCESS = 0
        for ele in NodeHamming.keys():
            if matrixHamming[key] == NodeHamming[ele]:
                SUCCESS = 1
                NUMBER_SECCESS += 1
                set_SUCCESS.append([key, ele, NodeHamming[ele]])
                break
        if PRINT == 1:
            print("FINISH: {}".format(key))

    if PRINT == 1:
        for ele in set_SUCCESS:
            print(ele)

    if NUMBER_SECCESS == TargetLine:
        # print("SUCCESS!")
        return "check matrix success!"
    else:
        print("CHECK MATRIX ERROR!!!!!!!!!!!!!!!!!!!")
        return "CHECK MATRIX ERROR!!!!!!!!!!!!!!!!!!!!"




if __name__ == "__main__":
    checkresult = check(1600, 1600, 1)  # Column number,  Row number, 1=PrintInformation
    print(checkresult)