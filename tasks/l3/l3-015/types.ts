export function pick(obj: any, keys: string[]): any {
  const result: any = {};
  keys.forEach((k) => {
    if (k in obj) result[k] = obj[k];
  });
  return result;
}

export function omit(obj: any, keys: string[]): any {
  const result: any = { ...obj };
  keys.forEach((k) => delete result[k]);
  return result;
}

export function mapValues(obj: any, fn: (v: any) => any): any {
  const result: any = {};
  Object.entries(obj).forEach(([k, v]) => {
    result[k] = fn(v);
  });
  return result;
}

export function filterKeys(obj: any, predicate: (k: string) => boolean): any {
  return Object.fromEntries(
    Object.entries(obj).filter(([k]) => predicate(k))
  );
}
