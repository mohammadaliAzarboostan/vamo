<script setup>
import { computed, ref } from "vue"
import { useRouter } from "vue-router"
import ChatPane from "../components/ChatPane.vue"
import { toneById, tradeById } from "../domain/catalog"
import { useBusinessStore } from "../stores/business"

const business = useBusinessStore()
const router = useRouter()
const pending = ref(false)

const choices = computed(() => {
  const last = business.interview.at(-1)
  if (pending.value || !last?.choices) return []
  return last.choices
})

const facts = computed(() => [
  ["نوع", business.profile.trade ? tradeById(business.profile.trade).label : "—"],
  ["نام", business.profile.name || "—"],
  ["جا", business.profile.city || "—"],
  ["لحن", business.profile.tone ? toneById(business.profile.tone).label : "—"],
  ["خدمات", business.profile.offerings || "—"],
  ["ساعت", business.profile.hours || "—"],
])

function pause(work) {
  pending.value = true
  window.setTimeout(() => {
    work()
    pending.value = false
  }, 420)
}

function onChoose(choice) {
  pause(() => business.answerChoice(choice))
}

function onSend(text) {
  pause(() => business.answerText(text))
}
</script>

<template>
  <section class="shell studio">
    <div class="intro">
      <p class="eyebrow">استودیو ساخت</p>
      <h1>با وَمو حرف بزن تا دستیار متولد شود.</h1>
      <p class="muted">پاسخ‌ها روی همین دستگاه می‌مانند. دستیار فقط همان‌ها را به مشتری می‌گوید.</p>
      <dl>
        <div v-for="[label, value] in facts" :key="label">
          <dt>{{ label }}</dt>
          <dd>{{ value }}</dd>
        </div>
      </dl>
      <div class="row">
        <button v-if="business.ready" type="button" class="go" @click="router.push('/desk')">
          برو به میز کار
        </button>
        <button type="button" class="quiet" @click="business.reset()">از نو</button>
      </div>
    </div>
    <ChatPane
      :messages="business.interview"
      :choices="choices"
      :disabled="pending || business.ready"
      placeholder="پاسخ صاحب کسب‌وکار"
      @choose="onChoose"
      @send="onSend"
    />
  </section>
</template>

<style scoped>
.studio {
  display: grid;
  grid-template-columns: 0.85fr 1.15fr;
  gap: 28px;
  padding: 36px 0 64px;
  align-items: start;
}

h1 {
  font-size: clamp(2rem, 4vw, 3.2rem);
  margin: 12px 0;
}

dl {
  margin: 22px 0;
  display: grid;
  gap: 10px;
}

dl div {
  display: grid;
  grid-template-columns: 72px 1fr;
  gap: 8px;
  padding-bottom: 8px;
  border-bottom: 1px solid var(--line);
}

dt {
  color: var(--ink-soft);
  font-weight: 700;
}

dd {
  margin: 0;
  font-weight: 700;
}

.row {
  display: flex;
  gap: 10px;
}

.go,
.quiet {
  border: 0;
  border-radius: 999px;
  padding: 10px 16px;
  font-weight: 800;
  cursor: pointer;
}

.go {
  background: var(--fill);
  color: var(--on-fill);
}

.quiet {
  background: transparent;
  border: 1px solid var(--line);
}

@media (max-width: 900px) {
  .studio {
    grid-template-columns: 1fr;
  }
}
</style>
