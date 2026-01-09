import sys
import os


class AdvancedVM:
    def __init__(self):
        # 64KB Memory
        self.memory = bytearray(65536)

        # Registers
        self.reg_a = 0x0000
        self.reg_b = 0x0000
        self.reg_c = 0x0000
        self.reg_i = 0x0000  # Instruction Counter (PC)
        self.reg_sp = 0xFFFF  # Stack Pointer (Starts at top of memory)

        # Flags
        self.flag_z = 0  # Zero Flag
        self.flag_n = 0  # Negative Flag

        self.running = False

    def load_program(self, filepath):
        if not os.path.exists(filepath):
            print(f"Error: File '{filepath}' not found.")
            sys.exit(1)
        with open(filepath, 'rb') as f:
            data = f.read()
            for i, byte in enumerate(data):
                self.memory[i] = byte
        print(f"Program loaded: {len(data)} bytes.")

    # --- MEMORY ACCESS HELPERS ---
    def fetch_byte(self):
        val = self.memory[self.reg_i]
        self.reg_i = (self.reg_i + 1) & 0xFFFF
        return val

    def fetch_word(self):
        high = self.fetch_byte()
        low = self.fetch_byte()
        return (high << 8) | low

    def read_mem(self, addr):
        a = addr & 0xFFFF
        return (self.memory[a] << 8) | self.memory[(a + 1) & 0xFFFF]

    def write_mem(self, addr, val):
        a = addr & 0xFFFF
        self.memory[a] = (val >> 8) & 0xFF
        self.memory[(a + 1) & 0xFFFF] = val & 0xFF

    # --- STACK HELPERS ---
    def push(self, val):
        # Decrement SP by 2, then write (Stack grows down)
        self.reg_sp = (self.reg_sp - 2) & 0xFFFF
        self.write_mem(self.reg_sp, val)

    def pop(self):
        # Read from SP, then increment by 2
        val = self.read_mem(self.reg_sp)
        self.reg_sp = (self.reg_sp + 2) & 0xFFFF
        return val

    # --- ALU HELPERS ---
    def update_flags(self, result):
        # Mask to 16-bit
        res = result & 0xFFFF

        # Zero Flag
        self.flag_z = 1 if res == 0 else 0

        # Negative Flag (Check 16th bit)
        self.flag_n = 1 if (res & 0x8000) else 0

        return res

    def debug_print(self):
        print(f"--- STATE ---")
        print(f"I: {self.reg_i:04X}  SP: {self.reg_sp:04X}  Flags: Z={self.flag_z} N={self.flag_n}")
        print(f"A: {self.reg_a:04X} ({self.reg_a})")
        print(f"B: {self.reg_b:04X} ({self.reg_b})")
        print(f"C: {self.reg_c:04X} ({self.reg_c})")
        print(f"-------------")

    def run(self):
        self.running = True
        print("Starting execution...")

        while self.running:
            if self.reg_i >= len(self.memory):
                print("Error: PC out of bounds.")
                break

            opcode = self.fetch_byte()

            # 00 HLT / FF HALT
            if opcode == 0x00 or opcode == 0xFF:
                print("HALT.")
                self.running = False

            # --- MEMORY (LOAD/STORE) ---
            elif opcode == 0x01:
                self.reg_a = self.fetch_word()  # LDA [val]
            elif opcode == 0x02:
                self.reg_b = self.fetch_word()  # LDB [val]
            elif opcode == 0x03:
                self.reg_c = self.fetch_word()  # LDC [val]
            elif opcode == 0x04:
                self.reg_a = self.read_mem(self.fetch_word())  # LMA [addr]
            elif opcode == 0x05:
                self.reg_b = self.read_mem(self.fetch_word())  # LMB [addr]
            elif opcode == 0x06:
                self.reg_c = self.read_mem(self.fetch_word())  # LMC [addr]
            elif opcode == 0x07:
                self.write_mem(self.fetch_word(), self.reg_a)  # WDA [addr]
            elif opcode == 0x08:
                self.write_mem(self.fetch_word(), self.reg_b)  # WDB [addr]
            elif opcode == 0x09:
                self.write_mem(self.fetch_word(), self.reg_c)  # WDC [addr]

            # Write Value provided to Address in Register
            elif opcode == 0x0A:
                self.write_mem(self.reg_a, self.fetch_word())  # WRA [val]
            elif opcode == 0x0B:
                self.write_mem(self.reg_b, self.fetch_word())  # WRB [val]
            elif opcode == 0x0C:
                self.write_mem(self.reg_c, self.fetch_word())  # WRC [val]

            # Load Indirect
            elif opcode == 0x0D:
                self.reg_a = self.read_mem(self.reg_b)  # LIA
            elif opcode == 0x0E:
                self.reg_b = self.read_mem(self.reg_a)  # LIB
            elif opcode == 0x0F:
                self.reg_c = self.read_mem(self.reg_b)  # LIC

            # Register Moves
            elif opcode == 0x10:
                self.reg_a, self.reg_b = self.reg_b, self.reg_a  # SWP
            elif opcode == 0x11:
                self.reg_b = self.reg_a  # MVA
            elif opcode == 0x12:
                self.reg_a = self.reg_b  # MVB

            # --- ALU ---
            elif opcode == 0x13:
                self.reg_a = self.update_flags(self.reg_a + self.reg_b)  # ADD
            elif opcode == 0x14:
                self.reg_a = self.update_flags(self.reg_a - self.reg_b)  # SUB
            elif opcode == 0x15:
                self.reg_a = self.update_flags(self.reg_a * self.reg_b)  # MLT
            elif opcode == 0x16:
                self.reg_a = self.update_flags(self.reg_a & self.reg_b)  # AND
            elif opcode == 0x17:
                self.reg_a = self.update_flags(self.reg_a | self.reg_b)  # ORG
            elif opcode == 0x18:
                self.reg_a = self.update_flags(self.reg_a ^ self.reg_b)  # XOR
            elif opcode == 0x19:
                self.reg_a = self.update_flags(~self.reg_a)  # NOT
            elif opcode == 0x1A:
                self.reg_a = self.update_flags(self.reg_a >> 1)  # RGT
            elif opcode == 0x1B:
                self.reg_a = self.update_flags(self.reg_a << 1)  # LFT
            elif opcode == 0x1C:
                self.reg_a = self.update_flags(self.reg_a + 1)  # INC
            elif opcode == 0x1D:
                self.reg_a = self.update_flags(self.reg_a - 1)  # DEC
            elif opcode == 0x1E:
                self.reg_a = 0
                self.update_flags(0)  # ZRO
            elif opcode == 0x1F:  # CMP
                # Compute (A - B), update flags, discard result
                self.update_flags(self.reg_a - self.reg_b)

            # --- FLOW CONTROL ---
            elif opcode == 0x20:
                self.reg_i = self.fetch_word()  # JMP
            elif opcode == 0x21:
                self.reg_i = self.reg_a  # JMA

            # Conditional Jumps (Comparisons)
            elif opcode == 0x22:  # RMP (Jump if A != B)
                addr = self.fetch_word()
                if self.reg_a != self.reg_b: self.reg_i = addr

            elif opcode == 0x23:  # DMP (Jump to A if Val == B)
                val = self.fetch_word()
                if val == self.reg_b: self.reg_i = self.reg_a

            elif opcode == 0x24:  # DRP (Jump to A if Val != B)
                val = self.fetch_word()
                if val != self.reg_b: self.reg_i = self.reg_a

            # Flag Based Jumps
            elif opcode == 0x25:  # JEQ (Jump if Z=1)
                addr = self.fetch_word()
                if self.flag_z == 1: self.reg_i = addr

            elif opcode == 0x26:  # JNE (Jump if Z=0)
                addr = self.fetch_word()
                if self.flag_z == 0: self.reg_i = addr

            elif opcode == 0x27:  # JGT (Jump if N=0 and Z=0)
                addr = self.fetch_word()
                if self.flag_n == 0 and self.flag_z == 0: self.reg_i = addr

            elif opcode == 0x28:  # JLT (Jump if N=1)
                addr = self.fetch_word()
                if self.flag_n == 1: self.reg_i = addr

            # --- STACK ---
            elif opcode == 0x29:  # PSH [val]
                val = self.fetch_word()
                self.push(val)

            elif opcode == 0x2A:  # PSA (Push A)
                self.push(self.reg_a)

            elif opcode == 0x2B:  # POP (Pop to A)
                self.reg_a = self.pop()

            elif opcode == 0x2C:  # CAL [addr]
                addr = self.fetch_word()
                self.push(self.reg_i)  # Push return address
                self.reg_i = addr  # Jump

            elif opcode == 0x2D:  # RET
                addr = self.pop()
                self.reg_i = addr

            # --- SYSTEM ---
            elif opcode == 0xFE:
                self.debug_print()

            else:
                print(f"Unknown Opcode: 0x{opcode:02X} at address 0x{self.reg_i - 1:04X}")
                self.running = False


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python vm.py <program.bin>")
    else:
        vm = AdvancedVM()
        vm.load_program(sys.argv[1])
        vm.run()