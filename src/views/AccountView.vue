<script setup>
import { computed, ref } from "vue"
import { useRoute } from "vue-router"
import { plans } from "../domain/plans"
import { useAccountStore } from "../stores/account"
import { useBusinessStore } from "../stores/business"

const account = useAccountStore()
const business = useBusinessStore()
const route = useRoute()
const mode = ref(route.query.plan ? "register" : "login")
const email = ref("")
const password = ref("")
const plan = ref(route.query.plan || "window")
const notice = ref("")
const link = computed(() => {
  const slug = account.session?.assistants?.at(-1)?.slug
  return slug ? `${window.location.origin}/a/${slug}` : ""
})
const embed = computed(() =>
  link.value ? `<iframe src="${link.value}" title="دستیار" style="width:100%;height:640px;border:0"></iframe>` : "",
)

function gmailOnly() {
  if (!email.value.trim().toLowerCase().endsWith("@gmail.com")) {
    notice.value = "فقط نشانی جیمیل پذیرفته می‌شود."
    return false
  }
  return true
}

async function submit() {
  notice.value = ""
  if (!gmailOnly()) return
  try {
    if (mode.value === "register") await account.register(email.value, password.value, plan.value)
    else await account.login(email.value, password.value)
  } catch (error) {
    notice.value = error.message
  }
}

async function publish() {
  notice.value = ""
  if (!business.ready) {
    notice.value = "اول در ساخت دستیار، کسب‌وکار را کامل کن."
    return
  }
  try {
    await account.publish(business.profile)
  } catch (error) {
    notice.value = error.message
  }
}
</script>

<template>
  <section class="shell auth">
    <div v-if="!account.signedIn" class="panel">
      <aside>
        <p class="eyebrow">اکانت وَمو</p>
        <h1>با جیمیل وارد شو و دستیار را روی دامنهٔ خودمان منتشر کن.</h1>
        <p>هر اکانت لینک مشتری جدا دارد. پلن، تعداد دستیار و سقف گفتگوی ماه را مشخص می‌کند.</p>
      </aside>
      <form @submit.prevent="submit">
        <div class="tabs" role="tablist">
          <button type="button" :class="{ on: mode === 'login' }" @click="mode = 'login'">ورود</button>
          <button type="button" :class="{ on: mode === 'register' }" @click="mode = 'register'">ثبت‌نام</button>
        </div>
        <label>
          جیمیل
          <input v-model="email" type="email" required placeholder="you@gmail.com" autocomplete="username" />
        </label>
        <label>
          رمز
          <input v-model="password" type="password" required minlength="8" placeholder="حداقل ۸ نویسه" autocomplete="current-password" />
        </label>
        <fieldset v-if="mode === 'register'">
          <legend>پلن شروع</legend>
          <label v-for="item in plans" :key="item.id" class="choice" :class="{ picked: plan === item.id }">
            <input v-model="plan" type="radio" name="plan" :value="item.id" />
            <span>{{ item.name }}</span>
            <small>{{ item.price }}</small>
          </label>
        </fieldset>
        <p v-if="notice" class="notice">{{ notice }}</p>
        <button class="go" type="submit">{{ mode === "register" ? "ساخت اکانت" : "ورود" }}</button>
      </form>
    </div>

    <div v-else class="panel desk">
      <aside>
        <p class="eyebrow">{{ account.session.email }}</p>
        <h1>پلن {{ plans.find((item) => item.id === account.session.plan)?.name }}</h1>
        <p>گفتگوی این ماه: {{ account.session.chats_used }} از {{ account.session.limits.monthly_chats }}</p>
        <button type="button" class="go" @click="publish">انتشار دستیار فعلی</button>
        <button type="button" class="quiet" @click="account.logout()">خروج</button>
      </aside>
      <div class="share">
        <p v-if="notice" class="notice">{{ notice }}</p>
        <template v-if="link">
          <h2>لینک مشتری</h2>
          <a :href="link">{{ link }}</a>
          <template v-if="account.session.plan !== 'counter'">
            <h2>کد سایت خودت</h2>
            <code>{{ embed }}</code>
          </template>
        </template>
        <ul>
          <li v-for="item in account.session.assistants" :key="item.slug">{{ item.name }} · /a/{{ item.slug }}</li>
        </ul>
      </div>
    </div>
  </section>
</template>

<style scoped>
.auth {
  padding: 42px 0 72px;
}

.panel {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 28px;
  align-items: start;
  background:
    radial-gradient(280px 180px at 100% 0%, color-mix(in srgb, var(--fill) 24%, transparent), transparent 70%),
    var(--card);
  border: 1px solid var(--line);
  border-radius: 32px;
  padding: 28px;
  box-shadow: var(--shadow);
}

aside h1 {
  font-size: clamp(1.8rem, 3vw, 2.6rem);
  margin: 12px 0;
}

form,
.share {
  display: grid;
  gap: 12px;
  background: color-mix(in srgb, var(--paper) 70%, transparent);
  border-radius: 24px;
  padding: 18px;
}

.tabs {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 6px;
  padding: 4px;
  border-radius: 999px;
  background: var(--paper);
}

.tabs button,
.go,
.quiet {
  border: 0;
  border-radius: 999px;
  padding: 10px 16px;
  font-weight: 800;
  cursor: pointer;
}

.tabs button {
  background: transparent;
  color: var(--ink-soft);
}

.tabs button.on {
  background: var(--ink);
  color: var(--paper);
}

label {
  display: grid;
  gap: 6px;
  font-weight: 800;
}

input[type="email"],
input[type="password"] {
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 12px 14px;
  background: var(--card);
  color: var(--ink);
  font: inherit;
}

fieldset {
  border: 0;
  margin: 0;
  padding: 0;
  display: grid;
  gap: 8px;
}

.choice {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 10px 12px;
  border-radius: 16px;
  border: 1px solid var(--line);
  background: var(--card);
}

.choice.picked {
  border-color: var(--fill);
}

.choice small {
  margin-inline-start: auto;
  color: var(--ink-soft);
}

.go {
  background: var(--fill);
  color: var(--on-fill);
}

.quiet {
  background: transparent;
  color: var(--ink);
  border: 1px solid var(--line);
}

.notice {
  margin: 0;
  color: var(--copper-deep);
  font-weight: 800;
}

code {
  display: block;
  white-space: pre-wrap;
  background: var(--night);
  color: var(--cream);
  border-radius: 16px;
  padding: 12px;
}

a {
  color: var(--leaf);
  font-weight: 800;
}

@media (max-width: 800px) {
  .panel {
    grid-template-columns: 1fr;
  }
}
</style>
