class DataManager {
  constructor(eventBus) {
    this.data = new Map();
    this.timers = [];

    eventBus.on("update", (key, value) => {
      this.data.set(key, value);
    });

    eventBus.on("delete", (key) => {
      this.data.delete(key);
    });

    // Poll for expired entries
    const timer = setInterval(() => {
      const now = Date.now();
      for (const [key, entry] of this.data) {
        if (entry.expiresAt && entry.expiresAt < now) {
          this.data.delete(key);
        }
      }
    }, 1000);

    this.timers.push(timer);
  }

  set(key, value, ttlMs) {
    this.data.set(key, {
      value,
      expiresAt: ttlMs ? Date.now() + ttlMs : null,
    });
  }

  get(key) {
    return this.data.get(key)?.value;
  }
}

module.exports = DataManager;
