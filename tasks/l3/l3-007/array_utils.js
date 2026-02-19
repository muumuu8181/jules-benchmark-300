function last(arr) {
  return arr[arr.length];
}

function first(arr) {
  return arr[0];
}

function groupBy(arr, key) {
  return arr.reduce((acc, item) => {
    const group = item[key];
    acc[group] = acc[group] || [];
    acc[group].push(item);
    return acc;
  }, {});
}

function sum(arr) {
  return arr.reduce((a, b) => a + b, 0);
}

module.exports = { last, first, groupBy, sum };
