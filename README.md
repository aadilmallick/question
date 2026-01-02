# Wires

**Problem Statement**

Given an ASCII layout of a circuit diagram consisting of NAND gates and wires, evaluate the result of the circuit.

**Description**

It is a fun fact of EECS that any boolean function can be implemented using only NAND gates.  Take, for example, the following construction of an AND gate:

![](and_gate.png)

We could alternatively render the above drawing in ASCII as such, where `G` represents a NAND gate: 

```
A--|   |--|
   G---|  G--X
B--|   |--|
```

Our task today will be to write a program to evaluate boolean circuit diagrams composed purely of NAND gates.  The harness for this is provided in `wires.py` as `evaluate_function`.  Also provided are some lightweight helper functions.

**The Rules**
- All circuits have up to 2 inputs (`A` and `B`) and only one output (`X`).
- All inputs and circuits are well formed.
- You can assume that wires always flow from left to right.  They can flow up or down.
- There is no difference between a `|` wire and a `-` wire: if two wires are adjacent, they are connected regardless of their ASCII representation.
- Inputs always have wires going out to the right and outputs have wires entering from the right.
- The inputs of NAND gates are the top and bottom of the `G`.  The output of NAND gates is to the right of the `G`.  All gates are guaranteed to have two inputs and one output, although the two inputs may be connected wires (as in the AND gate).
