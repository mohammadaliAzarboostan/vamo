import { defineStore } from "pinia"
import { greetCustomer, replyToCustomer } from "../domain/assistant"
import { advance, farewell, nextPrompt, opening, validateAnswer } from "../domain/interview"

const storageKey = "vamo.business"

function emptyProfile() {
  return {
    id: "",
    trade: "",
    name: "",
    city: "",
    tone: "",
    offerings: "",
    hours: "",
  }
}

function createBusinessId() {
  return `biz${Math.random().toString(16).slice(2)}${Date.now().toString(16)}`
}

function loadState() {
  try {
    const raw = localStorage.getItem(storageKey)
    if (!raw) return null
    return JSON.parse(raw)
  } catch {
    return null
  }
}

function createId() {
  return `${Date.now()}-${Math.random().toString(16).slice(2, 8)}`
}

export const useBusinessStore = defineStore("business", {
  state: () => {
    const saved = loadState()
    return {
      step: saved?.step ?? "trade",
      profile: { ...emptyProfile(), ...saved?.profile },
      interview: saved?.interview?.length ? saved.interview : opening.map((item) => ({ ...item, key: createId() })),
      customerThread: saved?.customerThread ?? [],
    }
  },
  getters: {
    ready: (state) => state.step === "done" && Boolean(state.profile.name),
  },
  actions: {
    persist() {
      localStorage.setItem(
        storageKey,
        JSON.stringify({
          step: this.step,
          profile: this.profile,
          interview: this.interview,
          customerThread: this.customerThread,
        }),
      )
    },
    pushInterview(message) {
      this.interview.push({ ...message, key: createId() })
    },
    answerChoice(choice) {
      if (this.step === "done") return
      this.pushInterview({ role: "owner", text: choice.label })

      if (this.step === "trade") this.profile.trade = choice.id
      if (this.step === "tone") this.profile.tone = choice.id

      this.step = advance(this.step)
      const prompt = nextPrompt(this.step)
      if (prompt) this.pushInterview(prompt)
      this.persist()
    },
    answerText(value) {
      const error = validateAnswer(this.step, value)
      this.pushInterview({ role: "owner", text: value.trim() })
      if (error) {
        this.pushInterview({ role: "vamo", text: error })
        this.persist()
        return
      }

      this.profile[this.step] = value.trim()
      this.step = advance(this.step)

      if (this.step === "done") {
        if (!this.profile.id) this.profile.id = createBusinessId()
        this.pushInterview(farewell(this.profile.name))
        this.customerThread = [
          { key: createId(), role: "assistant", text: greetCustomer(this.profile) },
        ]
        this.syncKnowledge()
      } else {
        const prompt = nextPrompt(this.step)
        if (prompt) this.pushInterview(prompt)
      }

      this.persist()
    },
    async syncKnowledge() {
      if (!this.profile.id || !this.profile.name) return
      try {
        await fetch(`/api/v1/businesses/${this.profile.id}/knowledge`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(this.profile),
        })
      } catch {
        // The desk still answers from local knowledge if the API is down.
      }
    },
    async askCustomer(question) {
      const text = question.trim()
      this.customerThread.push({ key: createId(), role: "guest", text })
      let answer = replyToCustomer(this.profile, text)
      let sources = []
      if (this.profile.id) {
        try {
          const response = await fetch(`/api/v1/businesses/${this.profile.id}/chat`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ question: text, tone: this.profile.tone || "محترمانه" }),
          })
          if (response.ok) {
            const data = await response.json()
            if (data.answer) answer = data.answer
            sources = data.sources || []
          }
        } catch {
          // Keep the local grounded reply.
        }
      }
      this.customerThread.push({ key: createId(), role: "assistant", text: answer, sources })
      this.persist()
    },
    updateKnowledge(patch) {
      this.profile = { ...this.profile, ...patch }
      this.persist()
      this.syncKnowledge()
    },
    reset() {
      this.step = "trade"
      this.profile = emptyProfile()
      this.interview = opening.map((item) => ({ ...item, key: createId() }))
      this.customerThread = []
      this.persist()
    },
  },
})
