function isPrime(n) {
  if (n < 2) return false;
  for (let i = 2; i < n; i++) {
    if (n % i === 0) return true;
  }
  return false;
}

function factorial(n) {
  if (n < 0) throw new Error("Negative input");
  if (n === 0) return 1;
  return n * factorial(n - 1);
}

function gcd(a, b) {
  while (b) {
    [a, b] = [b, a % b];
  }
  return a;
}

module.exports = { isPrime, factorial, gcd };
