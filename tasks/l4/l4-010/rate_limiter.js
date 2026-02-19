class RateLimiter {
  constructor(maxRequests, windowMs) {
    this.maxRequests = maxRequests;
    this.windowMs = windowMs;
    this.requests = new Map(); // IPアドレス → タイムスタンプの配列
  }

  isAllowed(ip) {
    const now = Date.now();
    if (!this.requests.has(ip)) {
      this.requests.set(ip, [now]);
      return true;
    }

    const timestamps = this.requests.get(ip).filter(
      (t) => now - t < this.windowMs
    );
    timestamps.push(now);
    this.requests.set(ip, timestamps);

    return timestamps.length <= this.maxRequests;
  }
}

module.exports = RateLimiter;
