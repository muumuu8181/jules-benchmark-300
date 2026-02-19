type OrderStatus = "pending" | "confirmed" | "shipped" | "delivered" | "cancelled";

export class OrderStateMachine {
  private status: OrderStatus;

  constructor() {
    this.status = "pending";
  }

  transition(next: OrderStatus): void {
    this.status = next; // どんな遷移も許可してしまっている
  }

  getStatus(): OrderStatus {
    return this.status;
  }
}
