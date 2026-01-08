# REGISTERS
A - general purpose 16 bits
B - general purpose 16 bits
I - instruction counter 16 bits


# INSTRUCTIONS
## Memory
01 [16 bits value] LDA (load direct to A)
02 [16 bits value] LDB (load direct to B)
03 [16 bits value] LMA (load from memory address to A)
04 [16 bits value] LMB (load from memory address to B)
05 [16 bits value] WDA (write to memory A to address provided)
06 [16 bits value] WDB (write to memory B to address provided)
07 [16 bits value] WRA (write to memory the value provided to address A)
08 [16 bits value] WRA (write to memory the value provided to address B)
09 LIA (load value into A from memory address held in B)
10 LIB (load value into B from memory address held in A)
11 SWP (swap register A and B)
## ALU
12 ADD (add A and B to A)
13 SUB (subtract A and B to A)
14 MLT (multiply A and B to A)
15 AND (AND-gate A and B to A)
16 ORG (OR-gate A and B to A)
17 XOR (XOR-gate A and B to A)
18 NOT (NOT-gate A to A)
19 RGT (right shift A)
1A LFT (left shift A)
## Flow Control
1B JMP [16 bits value] (set I to value provided)
1C JMA (set I to A)
1D CMP [16 bits value] (set I to value provided if A=B)
1E RMP [16 bits value] (set I to value provided if A!=B)
1F DMP [16 bits value] (set I to A if value provide = B)
## System
FE DBG (debug)
FF HALT (obvious)