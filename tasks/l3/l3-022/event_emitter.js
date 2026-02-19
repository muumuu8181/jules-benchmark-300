class EventEmitter {
  constructor() {
    this.listeners = {};
  }

  on(event, fn) {
    if (!this.listeners[event]) this.listeners[event] = [];
    this.listeners[event].push(fn);
    return this;
  }

  off(event, fn) {
    if (!this.listeners[event]) return this;
    this.listeners[event] = this.listeners[event].filter(
      (listener) => listener !== fn
    );
    return this;
  }

  emit(event, ...args) {
    (this.listeners[event] || []).forEach((fn) => fn(...args));
    return this;
  }

  once(event, fn) {
    const wrapper = (...args) => {
      fn(...args);
      this.off(event, fn); // バグ: wrapperではなくfnを削除しようとしている
    };
    return this.on(event, wrapper);
  }
}

module.exports = EventEmitter;
