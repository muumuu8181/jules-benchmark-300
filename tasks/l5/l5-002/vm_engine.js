class MiniVM {
  constructor() {
    this.stack = [];
    this.memory = new Map();
    this.pc = 0; // program counter
  }

  execute(bytecode) {
    // PUSH, POP, ADD, SUB, MUL, DIV, CALL, RET, JMP, JMPIF
    // のみ実装されている不完全な実装
    while (this.pc < bytecode.length) {
      const instr = bytecode[this.pc++];
      if (instr === "PUSH") {
        this.stack.push(bytecode[this.pc++]);
      } else if (instr === "ADD") {
        const b = this.stack.pop();
        const a = this.stack.pop();
        this.stack.push(a + b);
      }
      // 他の命令は未実装
    }
    return this.stack[this.stack.length - 1];
  }
}

module.exports = MiniVM;
