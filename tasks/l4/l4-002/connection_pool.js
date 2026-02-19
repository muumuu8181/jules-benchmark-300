class ConnectionPool {
  constructor(size = 10) {
    this.pool = Array.from({ length: size }, (_, i) => ({
      id: i,
      inUse: false,
      conn: createConnection(),
    }));
  }

  acquire() {
    const slot = this.pool.find((s) => !s.inUse);
    if (!slot) throw new Error("No connections available");
    slot.inUse = true;
    return slot.conn;
  }

  release(conn) {
    const slot = this.pool.find((s) => s.conn === conn);
    if (slot) slot.inUse = false;
  }

  async withConnection(fn) {
    const conn = this.acquire();
    const result = await fn(conn);
    this.release(conn);
    return result;
  }
}

function createConnection() {
  return { query: async (sql) => [] };
}

module.exports = ConnectionPool;
