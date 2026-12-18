<script setup>
import { onMounted, ref } from "vue"
import { useRoute } from "vue-router"

const route = useRoute()
const profile = ref(null)
const missing = ref(false)
const messages = ref([])
const draft = ref("")
const pending = ref(false)

onMounted(async () => {
  const response = await fetch(`/api/v1/public/${route.params.slug}`)
  if (!response.ok) {
    missing.value = true
    return
  }
  profile.value = await response.json()
  messages.value = [{ role: "assistant", text: `سلام، من دستیار ${profile.value.name} هستم. چه کمکی لازم داری؟` }]
})

async function send() {
  const question = draft.value.trim()
  if (!question || pending.value) return
  draft.value = ""
  messages.value.push({ role: "guest", text: question })
  pending.value = true
  try {
    const response = await fetch(`/api/v1/public/${route.params.slug}/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question }),
    })
    const data = await response.json()
    messages.value.push({
      role: "assistant",
      text: data.answer || data.detail || "پاسخی نیامد.",
      sources: data.sources || [],
    })
  } catch {
    messages.value.push({ role: "assistant", text: "ارتباط با دستیار قطع شد." })
  } finally {
    pending.value = false
  }
}
</script>

<template>
  <section class="shell public">
    <p v-if="missing">این دستیار پیدا نشد.</p>
    <template v-else-if="profile">
      <p class="eyebrow">{{ profile.city || "دستیار کسب‌وکار" }}</p>
      <h1>{{ profile.name }}</h1>
      <div class="thread">
        <p v-for="(message, index) in messages" :key="index" :class="message.role">
          {{ message.text }}
          <small v-if="message.sources?.length">{{ message.sources.map((item) => item.label).join(" · ") }}</small>
        </p>
      </div>
      <form @submit.prevent="send">
        <input v-model="draft" placeholder="سؤال مشتری" />
        <button type="submit" :disabled="pending">بفرست</button>
      </form>
      <small v-if="profile.badge">ساخته‌شده با وَمو</small>
    </template>
  </section>
</template>

<style scoped>
.public { padding: 42px 0 72px; max-width: 760px; display: grid; gap: 16px; }
h1 { font-size: clamp(2rem, 4vw, 3.2rem); }
.thread { display: grid; gap: 10px; }
.thread p { margin: 0; padding: 12px 14px; border-radius: 16px; max-width: 460px; }
.thread small { display: block; margin-top: 6px; opacity: 0.75; }
.assistant { background: var(--night); color: var(--cream); }
.guest { background: var(--sand); justify-self: end; }
form { display: flex; gap: 8px; }
input { flex: 1; border: 1px solid var(--line); border-radius: 999px; padding: 12px 16px; background: var(--card); font: inherit; }
button { border: 0; border-radius: 999px; padding: 10px 16px; background: var(--fill); color: var(--on-fill); font-weight: 800; cursor: pointer; }
small { color: var(--ink-soft); }
</style>
