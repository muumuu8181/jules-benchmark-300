type Observer<T> = {
  next: (value: T) => void;
  error?: (err: Error) => void;
  complete?: () => void;
};

export class Observable<T> {
  private subscribers: Observer<T>[] = [];

  subscribe(observer: Observer<T>): () => void {
    this.subscribers.push(observer);
    return () => {
      this.subscribers = this.subscribers.filter((s) => s !== observer);
    };
  }

  next(value: T): void {
    this.subscribers.forEach((s) => s.next(value));
  }

  // pipe, map, filter が未実装
}
