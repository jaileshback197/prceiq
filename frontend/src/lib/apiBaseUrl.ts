const defaultLocalApiUrl = 'http://localhost:3001'

function normalizeBaseUrl(url: string): string {
  let normalized = url.trim().replace(/\/+$/, '')
  if (normalized.endsWith('/api/v1')) {
    normalized = normalized.slice(0, -'/api/v1'.length)
  }
  return normalized
}

export function getApiBaseUrl(): string {
  const configured = import.meta.env.VITE_API_URL?.trim()
  if (configured) return normalizeBaseUrl(configured)

  if (typeof window !== 'undefined') {
    const host = window.location.hostname
    const isLocalHost = host === 'localhost' || host === '127.0.0.1'
    if (!isLocalHost) {
      // Allows same-origin deployments/reverse-proxy setups when env is missing.
      return window.location.origin
    }
  }

  return defaultLocalApiUrl
}
