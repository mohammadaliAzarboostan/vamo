import { defineStore } from "pinia"

const storageKey = "vamo.account"

function load() {
  try {
    return JSON.parse(localStorage.getItem(storageKey) || "null")
  } catch {
    return null
  }
}

export const useAccountStore = defineStore("account", {
  state: () => ({ session: load(), error: "" }),
  getters: {
    signedIn: (state) => Boolean(state.session?.token),
  },
  actions: {
    save(session) {
      this.session = session
      this.error = ""
      localStorage.setItem(storageKey, JSON.stringify(session))
    },
    async request(path, body) {
      const response = await fetch(path, {
        method: body ? "POST" : "GET",
        headers: {
          "Content-Type": "application/json",
          ...(this.session?.token ? { Authorization: `Bearer ${this.session.token}` } : {}),
        },
        body: body ? JSON.stringify(body) : undefined,
      })
      const data = await response.json().catch(() => ({}))
      if (!response.ok) throw new Error(data.detail || "درخواست انجام نشد.")
      return data
    },
    async register(email, password, plan) {
      this.save(await this.request("/api/v1/auth/register", { email, password, plan }))
    },
    async login(email, password) {
      this.save(await this.request("/api/v1/auth/login", { email, password }))
    },
    async requestOtp(phone) {
      return this.request("/api/v1/auth/otp/request", { phone })
    },
    async verifyOtp(phone, code, plan) {
      this.save(await this.request("/api/v1/auth/otp/verify", { phone, code, plan }))
    },
    async refresh() {
      if (!this.session?.token) return
      this.save(await this.request("/api/v1/me"))
    },
    async publish(profile) {
      const assistant = await this.request("/api/v1/me/assistants", profile)
      await this.refresh()
      return assistant
    },
    logout() {
      this.session = null
      localStorage.removeItem(storageKey)
    },
  },
})
