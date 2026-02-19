async function fetchData(url) {
  const response = fetch(url);
  const data = response.json();
  return data;
}

async function fetchMultiple(urls) {
  const results = urls.map(url => fetchData(url));
  return results;
}

async function retry(fn, times = 3) {
  for (let i = 0; i < times; i++) {
    try {
      return await fn();
    } catch (e) {
      if (i === times - 1) throw e;
    }
  }
}

module.exports = { fetchData, fetchMultiple, retry };
