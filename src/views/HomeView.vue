<script setup>
import { defineAsyncComponent, onMounted, ref } from "vue"
import { steps, trades } from "../domain/catalog"
import { plans } from "../domain/plans"
import { posts } from "../domain/posts"

const IsoDiorama = defineAsyncComponent(() => import("../components/IsoDiorama.vue"))

const scene = ref("clinic")

onMounted(() => {
  const sections = document.querySelectorAll(".block")
  const seen = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("in")
          seen.unobserve(entry.target)
        }
      })
    },
    { threshold: 0.18, rootMargin: "0px 0px -8% 0px" },
  )
  sections.forEach((section) => seen.observe(section))
})

const scenes = {
  shop: [
    { role: "guest", text: "ساعت چند می‌بندید؟" },
    { role: "assistant", text: "تا ۱۸ بازیم. اگر رنگ خاصی می‌خواهی همین‌جا بگو تا قبل از آمدنت کنار بگذارم." },
  ],
  clinic: [
    { role: "guest", text: "برای ویزیت باید ناشتا باشم؟" },
    { role: "assistant", text: "برای این ویزیت ناشتا لازم نیست. نوبت را ثبت می‌کنم و مطب قبل از ساعت تأیید می‌کند." },
  ],
}
</script>

<template>
  <div>
    <section class="hero shell">
      <div class="copy">
        <p class="eyebrow">برای مغازه، مطب و هر پیشخوانی</p>
        <h1>کسب‌وکارت حرف می‌زند.<br />تو فقط حقیقتش را بگو.</h1>
        <p class="lead muted">
          وَمو با صاحب کسب‌وکار گفتگو می‌کند و از همان پاسخ‌ها یک دستیار تمیز می‌سازد؛
          دستیاری که ساعت، خدمات و نوبت را با لحن همان جا جواب می‌دهد.
        </p>
        <div class="actions">
          <RouterLink class="primary" to="/studio">ساخت دستیار</RouterLink>
          <a class="ghost" href="#sample">نمونه گفتگو</a>
        </div>
      </div>
      <div class="stage">
        <IsoDiorama />
        <div class="chips">
          <article>
            <span>مطب</span>
            <strong>نوبت عصر ثبت شد</strong>
          </article>
          <article>
            <span>مغازه</span>
            <strong>ساعت کاری را بلد است</strong>
          </article>
        </div>
        <article class="card">
          <header>
            <i />
            <div>
              <strong>دستیار وَمو</strong>
              <small>ساخته‌شده از گفتگوی تو</small>
            </div>
          </header>
          <p class="q">مشتری: فردا جای خالی دارید؟</p>
          <p class="a">بین ۱۱ تا ۱۳ یک نوبت باز است. نامت را بگیرم تا مطب تأیید کند.</p>
        </article>
      </div>
    </section>

    <section id="flow" class="shell block">
      <h2>سه قدم، بدون پنل شلوغ</h2>
      <ol class="flow">
        <li v-for="(step, index) in steps" :key="step.title">
          <span>{{ ["۰۱", "۰۲", "۰۳"][index] }}</span>
          <h3>{{ step.title }}</h3>
          <p class="muted">{{ step.text }}</p>
        </li>
      </ol>
    </section>

    <section id="trades" class="shell block">
      <h2>یک محصول، پیشخوان‌های متفاوت</h2>
      <div class="grid">
        <article v-for="trade in trades" :key="trade.id">
          <h3>{{ trade.label }}</h3>
          <p class="hint">{{ trade.hint }}</p>
          <p>{{ trade.promise }}</p>
        </article>
      </div>
    </section>

    <section id="plans" class="shell block">
      <h2>سه پلن، یک دامنه</h2>
      <p class="muted">مشتری از لینک وَمو با دستیار همان کسب‌وکار حرف می‌زند. اکانت، سقف و نشان را پلن مشخص می‌کند.</p>
      <div class="plans">
        <article v-for="plan in plans" :key="plan.id" :class="{ featured: plan.featured }">
          <span v-if="plan.featured" class="ribbon">پیشنهاد وَمو</span>
          <p class="fit">{{ plan.fit }}</p>
          <h3>{{ plan.name }}</h3>
          <p class="price">{{ plan.price }}</p>
          <p class="period">{{ plan.period }}</p>
          <ul>
            <li v-for="point in plan.points" :key="point">{{ point }}</li>
          </ul>
          <RouterLink :to="`/account?plan=${plan.id}`">شروع با {{ plan.name }}</RouterLink>
        </article>
      </div>
    </section>

    <section id="blog" class="shell block">
      <h2>از وبلاگ وَمو</h2>
      <p class="muted">یادداشت کوتاه برای مغازه، مطب و لحنی که دستیار باید نگه دارد.</p>
      <div class="posts">
        <article v-for="post in posts" :key="post.slug">
          <time>{{ post.date }}</time>
          <h3>{{ post.title }}</h3>
          <p>{{ post.excerpt }}</p>
          <RouterLink :to="`/blog/${post.slug}`">خواندن یادداشت</RouterLink>
        </article>
      </div>
    </section>

    <section id="sample" class="shell block sample">
      <div>
        <h2>همان سؤال، دو شخصیت</h2>
        <p class="muted">دستیار عدد و وعده‌ای نمی‌سازد که صاحب کسب‌وکار نگفته باشد.</p>
        <div class="switch" role="tablist">
          <button type="button" :class="{ on: scene === 'clinic' }" @click="scene = 'clinic'">مطب</button>
          <button type="button" :class="{ on: scene === 'shop' }" @click="scene = 'shop'">مغازه</button>
        </div>
      </div>
      <Transition name="swap" mode="out-in">
        <div :key="scene" class="dialogue">
          <p v-for="line in scenes[scene]" :key="line.text" :class="line.role">{{ line.text }}</p>
        </div>
      </Transition>
    </section>
  </div>
</template>

<style scoped>
.hero {
  display: grid;
  grid-template-columns: 1.05fr 0.95fr;
  gap: 48px;
  align-items: center;
  padding: 54px 0 20px;
  min-height: calc(100vh - var(--header) - 40px);
}

h1 {
  font-size: clamp(2.4rem, 5vw, 4.4rem);
  margin: 16px 0;
}

.lead {
  font-size: 1.15rem;
  max-width: 38rem;
}

.actions {
  display: flex;
  gap: 12px;
  margin-top: 22px;
}

.primary,
.ghost {
  border-radius: 999px;
  padding: 12px 20px;
  font-weight: 800;
}

.primary {
  background: var(--fill);
  color: var(--on-fill);
}

.ghost {
  border: 1px solid var(--line);
  background: transparent;
}

.stage {
  display: grid;
  gap: 12px;
  align-content: center;
}

.chips {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}

.chips article,
.card,
.flow li,
.grid article,
.posts article {
  position: relative;
  overflow: hidden;
  background:
    radial-gradient(140px 90px at 100% 0%, color-mix(in srgb, var(--fill) 22%, transparent), transparent 72%),
    var(--card);
  border: 1px solid var(--line);
  box-shadow: var(--shadow);
  transition: transform 0.28s ease, border-color 0.28s ease, box-shadow 0.28s ease;
}

.chips article:hover,
.card:hover,
.flow li:hover,
.grid article:hover,
.posts article:hover {
  transform: translateY(-6px);
  border-color: color-mix(in srgb, var(--fill) 50%, var(--line));
  box-shadow: 0 22px 40px color-mix(in srgb, var(--fill) 18%, transparent);
}

.chips article {
  border-radius: 18px;
  padding: 12px 14px;
}

.card {
  border-radius: 28px;
  padding: 20px;
}

.card header {
  display: flex;
  gap: 10px;
  align-items: center;
}

.card i {
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: var(--leaf);
  display: block;
}

.card small,
.chips span,
.hint {
  color: var(--ink-soft);
}

.q,
.a {
  margin: 12px 0 0;
}

.a {
  background: var(--night);
  color: var(--cream);
  border-radius: 16px;
  padding: 12px 14px;
}

.chips strong,
.card strong {
  display: block;
}

.block {
  padding: 72px 0 10px;
  opacity: 0;
  transform: translateY(36px);
  transition:
    opacity 0.9s cubic-bezier(0.22, 1, 0.36, 1),
    transform 0.9s cubic-bezier(0.22, 1, 0.36, 1);
}

.block.in {
  opacity: 1;
  transform: none;
}

.block.in .flow li,
.block.in .grid article,
.block.in .posts article {
  animation: rise 0.8s cubic-bezier(0.22, 1, 0.36, 1) both;
}

.block.in .flow li:nth-child(2),
.block.in .grid article:nth-child(2),
.block.in .posts article:nth-child(2) {
  animation-delay: 0.08s;
}

.block.in .flow li:nth-child(3),
.block.in .grid article:nth-child(3),
.block.in .posts article:nth-child(3) {
  animation-delay: 0.16s;
}

.block.in .grid article:nth-child(4) {
  animation-delay: 0.24s;
}

.block.in .grid article:nth-child(5) {
  animation-delay: 0.32s;
}

.swap-enter-active,
.swap-leave-active {
  transition: opacity 0.45s ease, transform 0.45s cubic-bezier(0.22, 1, 0.36, 1);
}

.swap-enter-from,
.swap-leave-to {
  opacity: 0;
  transform: translateY(10px);
}

.flow {
  list-style: none;
  padding: 0;
  margin: 28px 0 0;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
}

.flow li,
.grid article {
  border-radius: 24px;
  padding: 22px;
}

.flow span {
  display: inline-grid;
  place-items: center;
  width: 48px;
  height: 48px;
  margin-bottom: 14px;
  border-radius: 16px;
  background: var(--fill);
  color: var(--on-fill);
  font-weight: 800;
}

.grid {
  margin-top: 28px;
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 12px;
}

.grid p {
  margin: 8px 0 0;
}

.plans {
  margin-top: 32px;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 18px;
  align-items: stretch;
}

.plans article {
  position: relative;
  overflow: hidden;
  border-radius: 28px;
  padding: 26px 22px 22px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  background:
    radial-gradient(180px 120px at 100% 0%, color-mix(in srgb, var(--fill) 28%, transparent), transparent 70%),
    var(--card);
  border: 1px solid var(--line);
  box-shadow: var(--shadow);
  transition: transform 0.28s ease, box-shadow 0.28s ease;
}

.plans article:hover {
  transform: translateY(-8px);
  box-shadow: 0 24px 48px color-mix(in srgb, var(--fill) 22%, transparent);
}

.plans article.featured {
  background:
    radial-gradient(220px 140px at 0% 0%, rgba(255, 255, 255, 0.22), transparent 55%),
    var(--fill);
  color: var(--on-fill);
  border-color: transparent;
}

.ribbon {
  align-self: flex-start;
  margin-bottom: 8px;
  padding: 4px 10px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.18);
  font-weight: 800;
  font-size: 0.9rem;
}

.plans .fit {
  margin: 0;
  color: var(--leaf);
  font-weight: 800;
}

.plans article.featured .fit,
.plans article.featured .period {
  color: rgba(255, 255, 255, 0.82);
}

.plans h3 {
  font-size: 2rem;
}

.plans .price {
  margin: 10px 0 0;
  font-size: 1.7rem;
  font-weight: 800;
  line-height: 1.3;
}

.plans .period {
  margin: 0 0 8px;
  color: var(--ink-soft);
}

.plans ul {
  margin: 8px 0 18px;
  padding: 0;
  list-style: none;
  display: grid;
  gap: 8px;
}

.plans li {
  position: relative;
  padding-inline-start: 22px;
}

.plans li::before {
  content: "";
  position: absolute;
  inset-inline-start: 0;
  top: 0.55em;
  width: 9px;
  height: 9px;
  border-radius: 50%;
  background: var(--fill);
}

.plans article.featured li::before {
  background: white;
}

.plans a {
  margin-top: auto;
  text-align: center;
  border-radius: 999px;
  padding: 12px 16px;
  font-weight: 800;
  background: var(--ink);
  color: var(--paper);
}

.plans article.featured a {
  background: white;
  color: var(--fill);
}

.plans a:hover {
  transform: translateY(-2px);
}

.posts {
  margin-top: 28px;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
}

.posts article {
  border-radius: 24px;
  padding: 22px;
  display: grid;
  gap: 8px;
  align-content: start;
}

.posts time {
  color: var(--leaf);
  font-weight: 800;
}

.posts a {
  font-weight: 800;
  color: var(--leaf);
  width: fit-content;
  border-bottom: 1px solid transparent;
}

.posts a:hover {
  border-bottom-color: var(--leaf);
}

.sample {
  display: grid;
  grid-template-columns: 0.8fr 1.2fr;
  gap: 28px;
  align-items: center;
  padding-bottom: 40px;
}

.switch {
  display: flex;
  gap: 8px;
  margin-top: 16px;
}

.switch button {
  border: 1px solid var(--line);
  background: transparent;
  border-radius: 999px;
  padding: 8px 16px;
  font-weight: 800;
  cursor: pointer;
}

.switch button.on {
  background: var(--ink);
  color: var(--paper);
}

.dialogue p {
  margin: 0 0 12px;
  padding: 14px 16px;
  border-radius: 18px;
  max-width: 460px;
  animation: rise 0.4s ease;
}

.dialogue .guest {
  background: var(--sand);
}

.dialogue .assistant {
  background: var(--night);
  color: var(--cream);
}

@keyframes rise {
  from {
    opacity: 0;
    transform: translateY(16px);
  }
  to {
    opacity: 1;
    transform: none;
  }
}

@media (max-width: 980px) {
  .hero,
  .sample,
  .flow,
  .grid,
  .plans,
  .posts {
    grid-template-columns: 1fr;
  }

}
</style>
