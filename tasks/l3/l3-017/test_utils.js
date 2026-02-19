const { groupBy, debounce, formatCurrency } = require("./utils");

describe("formatCurrency", () => {
  test("formats JPY correctly", () => {
    expect(formatCurrency(1000)).toMatch("1,000");
  });
});

describe("groupBy", () => {
  test("groups by key", () => {
    const data = [{ type: "a" }, { type: "b" }, { type: "a" }];
    const result = groupBy(data, "type");
    expect(result.a).toHaveLength(2);
  });
});
