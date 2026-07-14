export function currency(value) {
  return `¥${Number(value).toLocaleString('zh-CN')}`
}

export function compactNumber(value) {
  if (value >= 10000) return `${(value / 10000).toFixed(1)}万`
  return String(value)
}
