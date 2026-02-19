import { isValidEmail, isValidUrl } from "./validator";

describe("isValidEmail", () => {
  it("accepts standard email", () => {
    expect(isValidEmail("user@example.com")).toBe(true);
  });
  it("rejects missing @", () => {
    expect(isValidEmail("userexample.com")).toBe(false);
  });
});

describe("isValidUrl", () => {
  it("accepts https url", () => {
    expect(isValidUrl("https://example.com")).toBe(true);
  });
});
