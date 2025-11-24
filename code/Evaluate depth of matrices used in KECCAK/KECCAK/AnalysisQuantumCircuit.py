import copy
import re


def CalculateQuantumDepth(Base, XORList):
    NodeQuantumDepth = dict()
    for node in Base:
        NodeQuantumDepth[node] = 0

    Circuit = dict()
    for i in range(100):
        Circuit["{}".format(i)] = []

    UsedNode = dict()
    MaxDepth = 1
    currentUsedNode = dict()
    currentUsedNode["ALL"] = set()
    currentUsedNode["USED"] = set()
    currentUsedNode["UPDATE"] = set()
    UsedNode[str(MaxDepth)] = copy.deepcopy(currentUsedNode)

    for XOR in XORList:
        node1 = XOR[0]
        node2 = XOR[1]

        if node1 in UsedNode[str(MaxDepth)]["UPDATE"] or node2 in UsedNode[str(MaxDepth)]["UPDATE"]:
            MaxDepth += 1
            Circuit["{}".format(MaxDepth)].append(XOR)
            currentUsedNode = dict()
            currentUsedNode["ALL"] = {node1, node2}
            currentUsedNode["USED"] = {node2}
            currentUsedNode["UPDATE"] = {node1}
            UsedNode[str(MaxDepth)] = copy.deepcopy(currentUsedNode)
            continue

        FeasibleDepth = []
        minimumdepth1 = 1
        minimumdepth2 = 1
        for thisdepth in range(1, MaxDepth + 1):
            if node1 in UsedNode[str(thisdepth)]["ALL"]:
                minimumdepth1 = thisdepth
            if node2 in UsedNode[str(thisdepth)]["UPDATE"]:
                minimumdepth2 = thisdepth
        minimumdepth = max(minimumdepth1, minimumdepth2)
        for thisdepth in range(minimumdepth, MaxDepth + 1):
            if node1 not in UsedNode[str(thisdepth)]["ALL"] and node2 not in UsedNode[str(thisdepth)]["ALL"]:
                FeasibleDepth.append(thisdepth)
        FeasibleDepth.sort()

        if len(FeasibleDepth) == 0:  # no depth can be used
            MaxDepth += 1
            Circuit["{}".format(MaxDepth)].append(XOR)
            currentUsedNode = dict()
            currentUsedNode["ALL"] = {node1, node2}
            currentUsedNode["USED"] = {node2}
            currentUsedNode["UPDATE"] = {node1}
            UsedNode[str(MaxDepth)] = copy.deepcopy(currentUsedNode)
            continue

        chooseDepth = FeasibleDepth[0]

        Circuit["{}".format(chooseDepth)].append(XOR)

        UsedNode[str(chooseDepth)]["ALL"].add(node1)
        UsedNode[str(chooseDepth)]["ALL"].add(node2)
        UsedNode[str(chooseDepth)]["USED"].add(node2)
        UsedNode[str(chooseDepth)]["UPDATE"].add(node1)

    return [MaxDepth, Circuit]

def GenerateCircuitWithDepth(NumInput):
    Base = []
    for i in range(NumInput):
        Base.append(str(i))

    XORList = []
    with open("quantumcircuit.txt", "r") as f:
        lines = f.readlines()
        for line in lines:
            line = line.replace("\n", "")
            num = re.findall('\d+', line)
            XORList.append([num[0], num[1]])

    [MaxDepth, Circuit] = CalculateQuantumDepth(Base, XORList)
    for ele in Circuit:
        if Circuit[ele] != []:
            print("{}: {}".format(ele, Circuit[ele]))
    print("MaxDepth: {}".format(MaxDepth))

    # gate
    GateNumber = 0
    with open("quantumcircuit.txt", "r") as f:
        lines = f.readlines()
        for line in lines:
            line = line.replace("\n", "")
            if line != '':
                GateNumber += 1
    print("GateNumber: {}".format(GateNumber))

    # qubit
    QubitNumber = 0
    qubits = []
    with open("quantumcircuit.txt", "r") as f:
        lines = f.readlines()
        for line in lines:
            line = line.replace("\n", "")
            num = re.findall('\d+', line)
            if num[0] not in qubits:
                qubits.append(num[0])
            if num[1] not in qubits:
                qubits.append(num[1])
    print("QubitNumber: {}".format(len(qubits)))


if __name__ == "__main__":
    GenerateCircuitWithDepth(1600)  # Column number of the Matrix