<script setup>
import { posts } from "../domain/posts"
</script>

<template>
  <footer class="footer">
    <div class="shell">
      <div class="grid">
        <div class="brand">
          <strong>وَمو</strong>
          <p class="muted">
            دستیار هر کسب‌وکار، از گفتگو با صاحب همان کسب‌وکار ساخته می‌شود. جواب‌ها فقط از دانشی است که خودت نوشته‌ای.
          </p>
        </div>
        <nav aria-label="محصول">
          <h2>محصول</h2>
          <RouterLink to="/studio">ساخت دستیار</RouterLink>
          <RouterLink to="/desk">میز کار</RouterLink>
          <RouterLink to="/#trades">کسب‌وکارها</RouterLink>
          <RouterLink to="/#flow">مسیر ساخت</RouterLink>
          <RouterLink to="/#plans">پلن‌ها</RouterLink>
          <RouterLink to="/account">اکانت</RouterLink>
        </nav>
        <nav aria-label="وبلاگ">
          <h2>وبلاگ</h2>
          <RouterLink v-for="post in posts" :key="post.slug" :to="`/blog/${post.slug}`">
            {{ post.title }}
          </RouterLink>
        </nav>
        <div>
          <h2>داده</h2>
          <p class="muted">گفتگو و دانش کسب‌وکار روی همین مرورگر می‌ماند و به سرور فرستاده نمی‌شود.</p>
          <p class="muted">رابط راست‌به‌چپ است و با فونت دست‌خط خوانده می‌شود.</p>
        </div>
      </div>
      <div class="bar">
        <small>© ۱۴۰۵ وَمو</small>
        <small class="muted">نسخهٔ محلی برای ساخت و آزمون دستیار</small>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.footer {
  margin-top: 24px;
  background: var(--night);
  color: var(--cream);
  padding: 48px 0 28px;
}

.grid {
  display: grid;
  grid-template-columns: 1.4fr repeat(3, 1fr);
  gap: 32px;
}

h2 {
  font-size: 1rem;
  margin: 0 0 12px;
}

nav,
.brand p,
p {
  display: grid;
  gap: 8px;
}

.brand strong {
  font-size: 1.6rem;
}

a {
  color: var(--cream);
  opacity: 0.86;
}

a:hover {
  opacity: 1;
}

.muted {
  color: rgba(244, 246, 255, 0.72);
}

.bar {
  display: flex;
  justify-content: space-between;
  gap: 16px;
  margin-top: 36px;
  padding-top: 18px;
  border-top: 1px solid rgba(244, 246, 255, 0.14);
}

@media (max-width: 860px) {
  .grid,
  .bar {
    grid-template-columns: 1fr;
    flex-direction: column;
  }
}
</style>
