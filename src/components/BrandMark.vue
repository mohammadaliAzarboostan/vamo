<template>
  <span class="mark" aria-hidden="true">
    <svg viewBox="0 0 48 48">
      <rect width="48" height="48" rx="14" fill="currentColor" />
      <path
        d="M12 31c1.2-8 6-14 12-14s10.8 6 12 14"
        fill="none"
        stroke="var(--paper)"
        stroke-width="3"
        stroke-linecap="round"
      />
      <circle cx="24" cy="16.5" r="2.4" fill="#5b4dff" />
    </svg>
  </span>
</template>

<style scoped>
.mark {
  display: inline-flex;
  width: 36px;
  height: 36px;
  color: var(--ink);
}

svg {
  width: 100%;
  height: 100%;
}
</style>
