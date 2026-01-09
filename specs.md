# REGISTERS
A - general purpose 16 bits
B - general purpose 16 bits
C - general purpose 16 bits
I - instruction counter 16 bits
F - ALU flags (0000 0000 0000 00ZN)
* Z=1 if result=0 else Z=0
* N=1 if result is negative else N=0
SP - 16 bits stack pointer, start at 0xFFFF
# INSTRUCTIONS
## Halt
00 HLT
## Memory
01 [16 bits value] LDA (load direct to A)
02 [16 bits value] LDB (load direct to B)
03 [16 bits value] LDC (load direct to C)
04 [16 bits value] LMA (load from memory address to A)
05 [16 bits value] LMB (load from memory address to B)
06 [16 bits value] LMC (load from memory address to C)
07 [16 bits value] WDA (write to memory A to address provided)
08 [16 bits value] WDB (write to memory B to address provided)
09 [16 bits value] WDC (write to memory C to address provided)
0A [16 bits value] WRA (write to memory the value provided to address A)
0B [16 bits value] WRB (write to memory the value provided to address B)
0C [16 bits value] WRC (write to memory the value provided to address C)
0D LIA (load value into A from memory address held in B)
0E LIB (load value into B from memory address held in A)
0F LIC (load value into C from memory address held in B)
10 SWP (swap register A and B)
11 MVA (B = A)
12 MVB (A = B)
## ALU
13 ADD (add A and B to A)
14 SUB (subtract A and B to A)
15 MLT (multiply A and B to A)
16 AND (AND-gate A and B to A)
17 ORG (OR-gate A and B to A)
18 XOR (XOR-gate A and B to A)
19 NOT (NOT-gate A to A)
1A RGT (right shift A)
1B LFT (left shift A)
1C INC (A = A+1)
1D DEC (A = A-1)
1E ZRO (A = 0)
1F CMP (compute A-B without writing to A, updating SP)
## Flow Control
20 JMP [16 bits value] (set I to value provided)
21 JMA (set I to A)
22 RMP [16 bits value] (set I to value provided if A!=B)
23 DMP [16 bits value] (set I to A if value provided = B)
24 DRP [16 bits value] (set I to A if value provided != B)
25 JEQ [16 bits value] (set I to value provided if Z flag is 1)
26 JNE [16 bits value] (set I to value provided if Z flag is 0)
27 JGT [16 bits value] (set I to value provided if N flag is 0 and Z is 0)
28 JLT [16 bits value] (set I to value provided if N flag is 1)
## Stack
29 PSH [16 bits value] (push value provided to the stack)
2A PSA (push A to the stack)
2B POP (pop the stack and write to A)
2C CAL [16 bits value] (push I to the stack, then jump to addr)
2D RET (pop the stack into I)
## System
FE DBG (debug)
FF HALT (obvious)