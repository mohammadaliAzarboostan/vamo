<script setup>
import { computed } from "vue"
import ChatPane from "../components/ChatPane.vue"
import { sampleQuestions } from "../domain/assistant"
import { toneById, tradeById } from "../domain/catalog"
import { useBusinessStore } from "../stores/business"

const business = useBusinessStore()
const prompts = computed(() => sampleQuestions(business.profile.trade))
const trade = computed(() => tradeById(business.profile.trade))
const tone = computed(() => toneById(business.profile.tone))

function saveField(key, event) {
  business.updateKnowledge({ [key]: event.target.value })
}
</script>

<template>
  <section class="shell desk">
    <aside>
      <p class="eyebrow">میز کار {{ business.profile.name }}</p>
      <h1>{{ trade.label }} · {{ tone.label }}</h1>
      <p class="muted">دانش دستیار همین‌جا قابل اصلاح است. گفتگوی سمت چپ، نگاه مشتری است.</p>
      <label>
        خدمات
        <textarea rows="4" :value="business.profile.offerings" @change="saveField('offerings', $event)" />
      </label>
      <label>
        ساعت کاری
        <input :value="business.profile.hours" @change="saveField('hours', $event)" />
      </label>
      <label>
        محدوده
        <input :value="business.profile.city" @change="saveField('city', $event)" />
      </label>
      <div class="prompts">
        <button v-for="prompt in prompts" :key="prompt" type="button" @click="business.askCustomer(prompt)">
          {{ prompt }}
        </button>
      </div>
    </aside>
    <ChatPane
      :messages="business.customerThread"
      placeholder="سؤال مشتری"
      @send="business.askCustomer"
    />
  </section>
</template>

<style scoped>
.desk {
  display: grid;
  grid-template-columns: 0.85fr 1.15fr;
  gap: 28px;
  padding: 36px 0 64px;
  align-items: start;
}

h1 {
  font-size: clamp(1.8rem, 3vw, 2.6rem);
  margin: 12px 0;
}

label {
  display: grid;
  gap: 6px;
  font-weight: 800;
  margin-top: 14px;
}

input,
textarea {
  font-weight: 500;
  border: 1px solid var(--line);
  background: var(--card);
  border-radius: 16px;
  padding: 12px 14px;
  resize: vertical;
}

.prompts {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 18px;
}

.prompts button {
  border: 1px solid var(--line);
  background: var(--card);
  border-radius: 999px;
  padding: 8px 12px;
  cursor: pointer;
  font-weight: 700;
}

@media (max-width: 900px) {
  .desk {
    grid-template-columns: 1fr;
  }
}
</style>
