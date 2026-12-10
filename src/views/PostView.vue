<script setup>
import { computed } from "vue"
import { useRoute } from "vue-router"
import { postBySlug, posts } from "../domain/posts"

const route = useRoute()
const post = computed(() => postBySlug(route.params.slug))
const others = computed(() => posts.filter((item) => item.slug !== route.params.slug))
</script>

<template>
  <article v-if="post" class="shell post">
    <p class="eyebrow">{{ post.date }}</p>
    <h1>{{ post.title }}</h1>
    <p v-for="paragraph in post.body" :key="paragraph">{{ paragraph }}</p>
    <aside>
      <h2>یادداشت‌های دیگر</h2>
      <RouterLink v-for="item in others" :key="item.slug" :to="`/blog/${item.slug}`">
        {{ item.title }}
      </RouterLink>
    </aside>
  </article>
  <section v-else class="shell post">
    <h1>این یادداشت پیدا نشد</h1>
    <RouterLink to="/">بازگشت به خانه</RouterLink>
  </section>
</template>

<style scoped>
.post {
  padding: 48px 0 72px;
  max-width: 760px;
}

h1 {
  font-size: clamp(2rem, 4vw, 3.2rem);
  margin: 12px 0 20px;
}

p {
  font-size: 1.12rem;
}

aside {
  margin-top: 36px;
  display: grid;
  gap: 10px;
}

aside a {
  font-weight: 800;
  color: var(--leaf);
}
</style>
