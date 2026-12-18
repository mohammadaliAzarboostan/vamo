<script setup>
import { nextTick, ref, watch } from "vue"

const props = defineProps({
  messages: { type: Array, required: true },
  placeholder: { type: String, default: "بنویس…" },
  disabled: { type: Boolean, default: false },
  choices: { type: Array, default: () => [] },
})

const emit = defineEmits(["send", "choose"])
const draft = ref("")
const scroller = ref(null)

function submit() {
  const value = draft.value.trim()
  if (!value || props.disabled) return
  emit("send", value)
  draft.value = ""
}

watch(
  () => props.messages.length,
  async () => {
    await nextTick()
    if (scroller.value) scroller.value.scrollTop = scroller.value.scrollHeight
  },
)
</script>

<template>
  <section class="pane">
    <div ref="scroller" class="thread" role="log" aria-live="polite">
      <article
        v-for="message in messages"
        :key="message.key"
        class="bubble"
        :class="message.role"
      >
        <p>{{ message.text }}</p>
        <p v-if="message.sources?.length" class="sources">
          <span v-for="source in message.sources" :key="source.id">{{ source.label }}</span>
        </p>
      </article>
      <div v-if="choices.length" class="choices">
        <button
          v-for="choice in choices"
          :key="choice.id"
          type="button"
          @click="emit('choose', choice)"
        >
          {{ choice.label }}
        </button>
      </div>
    </div>
    <form class="composer" @submit.prevent="submit">
      <label class="sr" for="draft">پیام</label>
      <input
        id="draft"
        v-model="draft"
        :placeholder="placeholder"
        :disabled="disabled || choices.length > 0"
        autocomplete="off"
      />
      <button type="submit" :disabled="disabled || choices.length > 0">بفرست</button>
    </form>
  </section>
</template>

<style scoped>
.pane {
  display: flex;
  flex-direction: column;
  height: min(640px, calc(100dvh - var(--header) - 72px));
  min-height: 420px;
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
  overflow: hidden;
}

.thread {
  flex: 1;
  min-height: 0;
  overflow: auto;
  overscroll-behavior: contain;
  overflow-anchor: none;
  padding: 22px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.bubble {
  max-width: min(440px, 92%);
  padding: 12px 16px;
  border-radius: 20px;
  animation: rise 0.35s ease both;
}

.bubble p {
  margin: 0;
}

.sources {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-top: 8px;
  font-size: 0.78rem;
  opacity: 0.8;
}

.sources span {
  border: 1px solid currentColor;
  border-radius: 999px;
  padding: 2px 8px;
}

.bubble.vamo,
.bubble.assistant {
  background: var(--night);
  color: var(--cream);
  border-bottom-right-radius: 6px;
}

.bubble.owner,
.bubble.guest {
  align-self: flex-end;
  background: var(--sand);
  border-bottom-left-radius: 6px;
}

.choices {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.choices button,
.composer button {
  border: 0;
  cursor: pointer;
  background: var(--fill);
  color: var(--on-fill);
  border-radius: 999px;
  padding: 8px 14px;
  font-weight: 700;
}

.composer {
  display: flex;
  gap: 8px;
  padding: 14px;
  border-top: 1px solid var(--line);
  background: var(--card);
}

.composer input {
  flex: 1;
  border: 1px solid var(--line);
  border-radius: 999px;
  padding: 12px 16px;
  background: var(--paper);
  font-size: 1rem;
}

.composer button:disabled,
.composer input:disabled {
  opacity: 0.55;
  cursor: default;
}

.sr {
  position: absolute;
  width: 1px;
  height: 1px;
  overflow: hidden;
  clip: rect(0 0 0 0);
}

@keyframes rise {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}
</style>
