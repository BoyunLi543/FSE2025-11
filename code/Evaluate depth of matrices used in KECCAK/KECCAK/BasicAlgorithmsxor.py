import random
import math
import copy
import time

def generateBinaryTree(NodeName, outputnode, Node_List, Node_Hamming):
    hammingweight = outputnode.count(1)
    depth_max = math.log(hammingweight, 2)
    depth_max = math.ceil(depth_max)
    SIZE = len(Node_List[NodeName])

    This_Node_List = copy.deepcopy(Node_List)
    This_Node_Hammming = copy.deepcopy(Node_Hamming)

    Depth_circuit = dict()
    for ele in range(1, depth_max + 1):
        Depth_circuit[str(ele)] = []

    WorkingSet = [NodeName]
    PredureSet = []
    AdderNumber = 0

    depth_now = depth_max

    while depth_now > 0:
        symbol = 0
        while len(WorkingSet):
            symbol = 0
            random.shuffle(WorkingSet)
            ThisOutput = WorkingSet[0]

            # rule1: depth
            if len(This_Node_Hammming[ThisOutput]) <= 2 ** (depth_now - 1):
                PredureSet.append(ThisOutput)
                WorkingSet.remove(ThisOutput)
                symbol = 1
                continue

            # rule5: split
            number_1 = This_Node_List[ThisOutput].count(1)  # maximum hamming weight
            number_1_max = 2 ** (depth_now - 1)  # minimum hamming weight
            number_1_min = number_1 - 2 ** (depth_now - 1)
            possibleNumberCount = [i for i in range(number_1_min, number_1_max + 1)]
            random.shuffle(possibleNumberCount)
            numberCount = possibleNumberCount[0]  # the hamming weight of predecessor
            numberSite = This_Node_Hammming[ThisOutput]  # the site of 1
            random.shuffle(numberSite)
            newNode1 = [0 for _ in range(SIZE)]
            newNode2 = [0 for _ in range(SIZE)]
            newNode1Hamming = []
            newNode2Hamming = []
            for ele in range(len(numberSite)):
                thisbit = numberSite[ele]
                if ele < numberCount:
                    newNode1Hamming.append(thisbit)
                    newNode1[thisbit] = 1
                else:
                    newNode2Hamming.append(thisbit)
                    newNode2[thisbit] = 1
            newNode1Hamming.sort()
            newNode2Hamming.sort()
            # find
            symbol = 1
            if len(newNode1Hamming) == 1:
                node1name = "x"+str(newNode1Hamming[0])
            else:
                node1name = "a{0}".format(AdderNumber)
                AdderNumber = AdderNumber + 1
                This_Node_List[node1name] = newNode1
                This_Node_Hammming[node1name] = newNode1Hamming
                PredureSet.append(node1name)
            if len(newNode2Hamming) == 1:
                node2name = "x"+str(newNode2Hamming[0])
            else:
                node2name = "a{0}".format(AdderNumber)
                AdderNumber = AdderNumber + 1
                This_Node_List[node2name] = newNode2
                This_Node_Hammming[node2name] = newNode2Hamming
                PredureSet.append(node2name)
            circuit = [node1name, node2name, ThisOutput]
            Depth_circuit[str(depth_now)].append(circuit)

            WorkingSet.remove(ThisOutput)
            if symbol == 1:
                continue
            else:
                break
        depth_now -= 1
        WorkingSet = copy.deepcopy(PredureSet)
        PredureSet = []

    return Depth_circuit, This_Node_List, This_Node_Hammming


def getGraph(MATRIX, MATRIX1, ROW, COLUMN, DEPTH_DQC, DEPTH_DQX):


    COPY_Number = dict()
    for i in range(COLUMN):
        COPY_Number["x{}".format(i)] = 0
    Circuit_Node = []
    for times in range(2 ** DEPTH_DQC):
        for col in range(COLUMN):
            Circuit_Node.append("x"+str(col)+"_"+str(times))
    Circuit_Node_Depth_State = dict()
    for node in Circuit_Node:
        Circuit_Node_Depth_State[node] = []
        for dep in range(1, DEPTH_DQX + 1):
            Circuit_Node_Depth_State[node].append("None")

    Circuit_Depth_XOR = dict()
    for i in range(1, DEPTH_DQX + 1):
        Circuit_Depth_XOR[str(i)] = []

    Circuit_Depth_Node = dict()
    for i in range(1, DEPTH_DQX + 1):
        Circuit_Depth_Node[str(i)] = []

    Node = []
    OutputNode = []
    Node_Hamming = dict()
    Node_List = dict()
    TartgetNode = []


    for i in range(COLUMN):
        node = "x"+str(i)
        thislist = [0 for _ in range(COLUMN)]
        thislist[i] = 1
        Node_List[node] = thislist
        thishamming = [i]
        Node_Hamming[node] = thishamming

    for i in range(ROW):
        node = "y"+str(i)
        thislist = copy.deepcopy(MATRIX[i])
        Node_List[node] = thislist
        thishamming = []
        for ele in range(COLUMN):
            if thislist[ele] == 1:
                thishamming.append(ele)
        Node_Hamming[node] = thishamming
        OutputNode.append(node)



    for row in range(ROW):

        print("NOW TREAT OUTPUT {}".format(row))

        NodeName = "y"+str(row)
        outputnode = MATRIX[row]

        ThisDepthCircuit, ThisNodeList, ThisNodeHamming = generateBinaryTree(NodeName, outputnode, Node_List, Node_Hamming)

        node_tree_to_circuit = dict()  # 节点对应起到总的电路上
        for eachdepth in ThisDepthCircuit.keys():
            for eachcircuit in ThisDepthCircuit[eachdepth]:

                # print(eachcircuit)

                usednode1 = eachcircuit[0]
                usednode2 = eachcircuit[1]
                targetnode = eachcircuit[2]

                IsTargetNode = 0
                if targetnode[0] == 'y':
                    IsTargetNode = 1

                if usednode1 not in node_tree_to_circuit.keys():
                    node_tree_to_circuit[usednode1] = usednode1
                if usednode2 not in node_tree_to_circuit.keys():
                    node_tree_to_circuit[usednode2] = usednode2
                if targetnode not in node_tree_to_circuit.keys():
                    node_tree_to_circuit[targetnode] = targetnode

                CurrentNumber = -1
                if usednode1[0] == 'x':
                    UsedNumber = COPY_Number[usednode1]
                    if UsedNumber == 0:
                        CurrentNumber = UsedNumber
                        COPY_Number[usednode1] += 1
                    else:

                        for possiblenumber in range(0, UsedNumber):
                            thisnode = usednode1+"_"+str(possiblenumber)

                            if thisnode in TartgetNode:
                                continue

                            if Circuit_Node_Depth_State[thisnode][int(eachdepth) - 1] != "None":
                                continue

                            updatepre = 0
                            if int(eachdepth) - 1 > 0:
                                for possibledepth in range(0, int(eachdepth) - 1):
                                    if Circuit_Node_Depth_State[thisnode][possibledepth] == "UPDATE":
                                        updatepre = 1
                                        break
                                if updatepre == 1:
                                    continue

                            usedafter = 0
                            if int(eachdepth) - 1 < DEPTH_DQX:
                                for possibledepth in range(int(eachdepth), DEPTH_DQX):
                                    if Circuit_Node_Depth_State[thisnode][possibledepth] != "None":
                                        usedafter = 1
                                        break
                                if usedafter == 1:
                                    continue

                            CurrentNumber = possiblenumber
                            break

                        if CurrentNumber == -1:
                            CurrentNumber = UsedNumber
                            COPY_Number[usednode1] += 1

                    newnode1 = usednode1 + "_" + str(CurrentNumber)
                    node_tree_to_circuit[usednode1] = newnode1
                    Circuit_Node_Depth_State[newnode1][int(eachdepth)-1] = "USED"  # 更新状态
                else:
                    newnode1 = node_tree_to_circuit[usednode1]
                    Circuit_Node_Depth_State[newnode1][int(eachdepth) - 1] = "USED"  # 更新状态

                CurrentNumber = -1
                if usednode2[0] == 'x':
                    UsedNumber = COPY_Number[usednode2]
                    if UsedNumber == 0: # 说明这个值还没被人用过
                        CurrentNumber = UsedNumber
                        COPY_Number[usednode2] += 1
                    else:

                        for possiblenumber in range(0, UsedNumber):
                            thisnode = usednode2 + "_" + str(possiblenumber)

                            if thisnode in TartgetNode:
                                continue

                            if Circuit_Node_Depth_State[thisnode][int(eachdepth) - 1] != "None":
                                continue

                            updatepre = 0
                            if int(eachdepth) - 1 > 0:
                                for possibledepth in range(0, int(eachdepth) - 1):
                                    if Circuit_Node_Depth_State[thisnode][possibledepth] == "UPDATE":
                                        updatepre = 1
                                        break
                                if updatepre == 1:
                                    continue

                            usedafter = 0
                            if int(eachdepth) - 1 < DEPTH_DQX:
                                for possibledepth in range(int(eachdepth), DEPTH_DQX):
                                    if Circuit_Node_Depth_State[thisnode][possibledepth] != "None":
                                        usedafter = 1
                                        break
                                if usedafter == 1:
                                    continue

                            CurrentNumber = possiblenumber
                            break

                        if CurrentNumber == -1:
                            CurrentNumber = UsedNumber
                            COPY_Number[usednode2] += 1

                    newnode2 = usednode2 + "_" + str(CurrentNumber)
                    node_tree_to_circuit[usednode2] = newnode2
                    Circuit_Node_Depth_State[newnode2][int(eachdepth)-1] = "UPDATE"  # 更新状态
                    node_tree_to_circuit[targetnode] = newnode2
                    if newnode1 in Circuit_Depth_Node[eachdepth]:
                        print("error!")
                    else:
                        Circuit_Depth_Node[eachdepth].append(newnode1)
                    if newnode2 in Circuit_Depth_Node[eachdepth]:
                        print("error!")
                    else:
                        Circuit_Depth_Node[eachdepth].append(newnode2)
                    Circuit_Depth_XOR[eachdepth].append([newnode2, newnode1])

                else:
                    newnode2 = node_tree_to_circuit[usednode2]
                    Circuit_Node_Depth_State[newnode2][int(eachdepth) - 1] = "UPDATE"  # 更新状态
                    node_tree_to_circuit[targetnode] = newnode2
                    if newnode1 in Circuit_Depth_Node[eachdepth]:
                        print("error!")
                    else:
                        Circuit_Depth_Node[eachdepth].append(newnode1)
                    if newnode2 in Circuit_Depth_Node[eachdepth]:
                        print("error!")
                    else:
                        Circuit_Depth_Node[eachdepth].append(newnode2)
                    Circuit_Depth_XOR[eachdepth].append([newnode2, newnode1])

                if IsTargetNode == 1:
                    TartgetNode.append(newnode2)



    NodeFroDepth = dict()
    for key in Circuit_Depth_XOR.keys():
        NodeFroDepth[key] = []
        for list in Circuit_Depth_XOR[key]:
            for node in list:
                NodeFroDepth[key].append(node)
        NodeFroDepth[key].sort()
    for key in Circuit_Depth_XOR.keys():
        for i in range(0, len(Circuit_Depth_XOR[key])-1):
            for j in range(i+1, len(Circuit_Depth_XOR[key])):
                if Circuit_Depth_XOR[key][i] == Circuit_Depth_XOR[key][j]:
                    print("ERROR! node repeat")


    for i in range(0, len(TartgetNode) - 1):
        for j in range(i + 1, len(TartgetNode)):
            if TartgetNode[i] == TartgetNode[j]:
                print("ERROR! target node repeat")

    Circuit_Node_Hamming = dict()
    for key in Circuit_Node_Depth_State.keys():
        heng = -1
        for i in range(len(key)):
            if key[i] == "_":
                heng = i
        num = key[1:heng]
        num = int(num)
        Circuit_Node_Hamming[key] = [num]

    for depth in Circuit_Depth_XOR.keys():
        for xor in Circuit_Depth_XOR[depth]:
            targetnode = xor[0]
            usednode = xor[1]
            targethamming = Circuit_Node_Hamming[targetnode]
            usedhamming = Circuit_Node_Hamming[usednode]
            for eachbit in usedhamming:
                if eachbit in targethamming:
                    targethamming.remove(eachbit)
                else:
                    targethamming.append(eachbit)
            targethamming.sort()
            Circuit_Node_Hamming[targetnode] = copy.deepcopy(targethamming)

    TargetNodeNumber = len(MATRIX)
    MatchedNumber = 0
    for i in range(len(TartgetNode)):
        targetnode = TartgetNode[i]
        targhthamming = Circuit_Node_Hamming[targetnode].sort()
        matrixnode = "y"+str(i)
        matrixnodehamming = Node_Hamming[matrixnode].sort()
        if targhthamming == matrixnodehamming:
            MatchedNumber += 1
    if MatchedNumber == TargetNodeNumber:
        print("output node verified right!")
    else:
        print("ERROR!!! output node")


    Circuit_Depth_COPY = dict()
    for key in COPY_Number.keys():
        Circuit_Depth_COPY[key] = dict()
        Maxnumber = COPY_Number[key]
        thisNodeList = [key+"_0"]
        CompleteCOPYdepth = math.floor(math.log(Maxnumber, 2))
        PartialCOPYtime = Maxnumber - 2**CompleteCOPYdepth

        for eachdepth in range(CompleteCOPYdepth):
            Circuit_Depth_COPY[key][str(eachdepth)] = []
            nextnum = len(thisNodeList)
            for i in range(len(thisNodeList)):
                newnode = key+"_{}".format(nextnum+i)
                thisNodeList.append(newnode)
                Circuit_Depth_COPY[key][str(eachdepth)].append([newnode, thisNodeList[i]])

        if PartialCOPYtime != 0:
            Circuit_Depth_COPY[key][str(CompleteCOPYdepth)] = []
            nextnum = len(thisNodeList)
            for i in range(PartialCOPYtime):
                newnode = key + "_{}".format(nextnum + i)
                thisNodeList.append(newnode)
                Circuit_Depth_COPY[key][str(CompleteCOPYdepth)].append([newnode, thisNodeList[i]])


    MaxDQC = 0
    MaxCOPY = 0
    for key in COPY_Number.keys():
        if COPY_Number[key] > MaxCOPY:
            MaxCOPY = COPY_Number[key]
    MaxDQC = math.log(MaxCOPY, 2)
    MaxDQC = math.ceil(MaxDQC)
    FinalCircuitWithDepth = []

    for eachdepth in range(MaxDQC):
        thiscircuit = []
        for eachnode in Circuit_Depth_COPY.keys():
            if str(eachdepth) in Circuit_Depth_COPY[eachnode].keys():
                for eachxor in Circuit_Depth_COPY[eachnode][str(eachdepth)]:
                    thiscircuit.append(eachxor)
        FinalCircuitWithDepth.append(thiscircuit)

    for key in Circuit_Depth_XOR:
        thislist = copy.deepcopy(Circuit_Depth_XOR[key])
        FinalCircuitWithDepth.append(thislist)


    NodeinCOPY = []
    NodeinXOR = []
    for key in Circuit_Depth_COPY.keys():
        if len(Circuit_Depth_COPY[key]) == 0:
            NodeinCOPY.append("{}_0".format(key))
        for depth in Circuit_Depth_COPY[key].keys():
            for xor in Circuit_Depth_COPY[key][depth]:
                for node in xor:
                    if node not in NodeinCOPY:
                        NodeinCOPY.append(node)
    for key in Circuit_Depth_XOR.keys():
        for xor in Circuit_Depth_XOR[key]:
            for node in xor:
                if node not in NodeinXOR:
                    NodeinXOR.append(node)
    NodeinCOPY.sort()
    NodeinXOR.sort()
    for node in NodeinCOPY:
        if node not in NodeinXOR:
            print("ERROR! 1{}".format(node))
    for node in NodeinXOR:
        if node not in NodeinCOPY:
            print("ERROR! 2{}".format(node))


    firstqubitnumber = len(COPY_Number)
    QUBIT_NODE = dict()
    NODE_QUBIT = dict()

    nextqubit = 0

    for eachnode in COPY_Number.keys():
        node = eachnode+"_0"
        QUBIT_NODE[str(nextqubit)] = node
        NODE_QUBIT[node] = str(nextqubit)
        nextqubit += 1

    for node in NodeinCOPY:
        if node not in NODE_QUBIT.keys():
            NODE_QUBIT[node] = str(nextqubit)
            QUBIT_NODE[str(nextqubit)] = node
            nextqubit += 1

    UpdateFinalCircuitWithDepth = []
    for eachdepth in FinalCircuitWithDepth:
        newlist = []
        for eachxor in eachdepth:
            newxor = [NODE_QUBIT[eachxor[0]], NODE_QUBIT[eachxor[1]]]
            newlist.append(newxor)
        UpdateFinalCircuitWithDepth.append(newlist)


    # for eachdepth in UpdateFinalCircuitWithDepth:
    #     for eachxor in eachdepth:
    #         print("CNOT | (x_in[{}], x_in[{}])".format(eachxor[0], eachxor[1]))
    with open("quantumcircuit.txt", 'w') as f:
        for eachdepth in UpdateFinalCircuitWithDepth:
            for eachxor in eachdepth:
                f.write("CNOT | (x_in[{}], x_in[{}])\n".format(eachxor[0], eachxor[1]))


    from check_sxor_circuit_with_matrix import check
    checkresult = check(len(COPY_Number), len(OutputNode))
    print(checkresult)

    minimumdepth = len(UpdateFinalCircuitWithDepth)
    minimumGate = 0
    for eachdepth in UpdateFinalCircuitWithDepth:
        minimumGate += len(eachdepth)
    minimumCircuit = UpdateFinalCircuitWithDepth

    return [minimumdepth, minimumGate, minimumCircuit]












