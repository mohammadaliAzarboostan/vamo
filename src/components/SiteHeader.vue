<script setup>
import { useRoute } from "vue-router"
import { useTheme } from "../composables/useTheme"
import BrandMark from "./BrandMark.vue"

const route = useRoute()
const { theme, toggle } = useTheme()
</script>

<template>
  <header class="header">
    <div class="shell bar">
      <RouterLink class="brand" to="/" aria-label="وَمو، صفحه اصلی">
        <BrandMark />
        <span>وَمو</span>
      </RouterLink>
      <nav class="nav" aria-label="اصلی">
        <a href="/#flow">مسیر</a>
        <a href="/#trades">کسب‌وکارها</a>
        <a href="/#blog">وبلاگ</a>
        <RouterLink to="/studio" :class="{ on: route.name === 'studio' }">ساخت دستیار</RouterLink>
        <RouterLink to="/desk" :class="{ on: route.name === 'desk' }">میز کار</RouterLink>
        <RouterLink to="/#plans">پلن‌ها</RouterLink>
        <RouterLink to="/account" :class="{ on: route.name === 'account' }">اکانت</RouterLink>
      </nav>
      <div class="actions">
      <button
        type="button"
        class="theme"
        :aria-label="theme === 'dark' ? 'حالت روشن' : 'حالت تیره'"
        @click="toggle"
      >
        <svg v-if="theme === 'dark'" viewBox="0 0 24 24" aria-hidden="true">
          <circle cx="12" cy="12" r="4" fill="currentColor" />
          <path
            d="M12 2.5v2.2M12 19.3v2.2M4.6 4.6l1.6 1.6M17.8 17.8l1.6 1.6M2.5 12h2.2M19.3 12h2.2M4.6 19.4l1.6-1.6M17.8 6.2l1.6-1.6"
            fill="none"
            stroke="currentColor"
            stroke-width="1.7"
            stroke-linecap="round"
          />
        </svg>
        <svg v-else viewBox="0 0 24 24" aria-hidden="true">
          <path
            d="M15.5 3.2a8.2 8.2 0 1 0 5.3 12.6A7 7 0 0 1 15.5 3.2Z"
            fill="currentColor"
          />
        </svg>
      </button>
      <RouterLink class="cta" to="/studio">شروع گفتگو</RouterLink>
      </div>
    </div>
  </header>
</template>

<style scoped>
.header {
  position: sticky;
  top: 0;
  z-index: 20;
  height: var(--header);
  backdrop-filter: blur(16px);
  background: var(--header-bg);
  border-bottom: 1px solid var(--line);
}

.bar {
  height: 100%;
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  gap: 16px;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  font-weight: 800;
  font-size: 1.45rem;
  justify-self: start;
  transition: transform 0.25s ease;
}

.brand:hover {
  transform: translateY(-1px);
}

.nav {
  display: flex;
  justify-content: center;
  gap: 6px;
  color: var(--ink-soft);
  font-weight: 700;
}

.nav a {
  position: relative;
  padding: 8px 12px;
  border-radius: 999px;
  transition: color 0.2s ease, background 0.2s ease, transform 0.2s ease;
}

.nav a:hover,
.nav a:focus-visible {
  color: var(--ink);
  background: color-mix(in srgb, var(--fill) 16%, transparent);
  transform: translateY(-1px);
}

.nav a.on {
  color: var(--cream);
  background: var(--fill);
}

.actions {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 10px;
}

.theme {
  width: 40px;
  height: 40px;
  display: grid;
  place-items: center;
  border: 1px solid var(--line);
  background: var(--card);
  color: var(--ink);
  border-radius: 50%;
  padding: 0;
  cursor: pointer;
  transition: transform 0.35s ease, background 0.2s ease, border-color 0.2s ease;
}

.theme:hover {
  transform: rotate(-18deg) scale(1.06);
  background: color-mix(in srgb, var(--fill) 18%, var(--card));
  border-color: transparent;
}

.theme svg {
  width: 20px;
  height: 20px;
}

.cta {
  background: var(--ink);
  color: var(--paper);
  border-radius: 999px;
  padding: 8px 16px;
  font-weight: 700;
  transition: transform 0.2s ease, box-shadow 0.2s ease, background 0.2s ease;
}

.cta:hover {
  transform: translateY(-2px);
  background: var(--fill);
  color: var(--on-fill);
  box-shadow: 0 10px 24px color-mix(in srgb, var(--fill) 35%, transparent);
}

@media (max-width: 980px) {
  .bar {
    grid-template-columns: auto 1fr;
  }

  .nav {
    display: none;
  }
}
</style>
