function getFullName(user) {
  return user.firstName.trim() + " " + user.lastName.trim();
}

function formatCurrency(amount, currency = "JPY") {
  return new Intl.NumberFormat("ja-JP", {
    style: "currency",
    currency,
  }).format(amount);
}

function debounce(fn, delay) {
  let timer;
  return function (...args) {
    clearTimeout(timer);
    timer = setTimeout(() => fn.apply(this, args), delay);
  };
}

module.exports = { getFullName, formatCurrency, debounce };
