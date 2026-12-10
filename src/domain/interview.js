import { tones, trades } from "./catalog"

export const opening = [
  {
    id: "hello",
    role: "vamo",
    text: "سلام. من وَمو هستم. چند سؤال کوتاه می‌پرسم تا دستیار کسب‌وکارت ساخته شود؛ نه یک ربات عمومی، نسخه‌ای که مال خودت باشد.",
  },
  {
    id: "ask-trade",
    role: "vamo",
    text: "کسب‌وکارت به کدام فضا نزدیک‌تر است؟",
    choices: trades.map(({ id, label }) => ({ id, label })),
  },
]

const prompts = {
  name: "نام کسب‌وکار را همان‌طور که مشتری باید بشنود بنویس.",
  city: "در کدام شهر یا محله هستی؟ اگر آدرس دقیق نداری، همان محدوده کافی است.",
  tone: "دستیار با چه لحنی با مشتری حرف بزند؟",
  offerings: "خدمات یا کالاهای اصلی را در یک یا دو جمله بگو. همین متن، دانش دستیار می‌شود.",
  hours: "ساعت کاری را بنویس. مثلاً شنبه تا چهارشنبه ۹ تا ۱۸.",
}

export function nextPrompt(step) {
  if (step === "tone") {
    return {
      id: "ask-tone",
      role: "vamo",
      text: prompts.tone,
      choices: tones.map(({ id, label }) => ({ id, label })),
    }
  }

  if (!prompts[step]) return null

  return {
    id: `ask-${step}`,
    role: "vamo",
    text: prompts[step],
  }
}

export function farewell(name) {
  return {
    id: "ready",
    role: "vamo",
    text: `دستیار «${name}» آماده است. از این به بعد سؤال‌های تکراری مشتری را با همین دانش جواب می‌دهد. می‌توانی پشت میز کار ببینی چطور حرف می‌زند.`,
  }
}

const order = ["trade", "name", "city", "tone", "offerings", "hours", "done"]

export function advance(step) {
  const index = order.indexOf(step)
  return order[Math.min(index + 1, order.length - 1)]
}

export function validateAnswer(step, value) {
  const text = value.trim()
  if (step === "name" && text.length < 2) return "نام را کمی کامل‌تر بنویس."
  if (step === "city" && text.length < 2) return "شهر یا محله را بنویس."
  if (step === "offerings" && text.length < 8) return "حداقل یک جمله درباره خدمات بنویس."
  if (step === "hours" && text.length < 3) return "ساعت کاری را مشخص کن."
  return ""
}
