import { toneById, tradeById } from "./catalog"

export function voiceLine(profile) {
  const tone = toneById(profile.tone)
  if (profile.tone === "formal") return "با احترام پاسخ می‌دهم."
  if (profile.tone === "calm") return "کوتاه و دقیق می‌گویم."
  return tone.line
}

export function greetCustomer(profile) {
  const trade = tradeById(profile.trade)
  const place = profile.city ? ` در ${profile.city}` : ""
  return `سلام، من دستیار ${profile.name} هستم${place}. ${voiceLine(profile)} درباره ${trade.label} چه کمکی لازم داری؟`
}

export function replyToCustomer(profile, question) {
  const text = question.trim()
  const trade = tradeById(profile.trade)

  if (!text) return "سؤالت را بنویس تا از روی دانش همین کسب‌وکار جواب بدهم."

  if (/ساعت|باز|تعطیل|کی.?می|زمان کار/.test(text)) {
    return `${profile.name} این‌طور کار می‌کند: ${profile.hours}. اگر بیرون از این بازه پیام بدهی، همان را برای پیگیری نگه می‌دارم.`
  }

  if (/کجا|آدرس|محله|شهر|مسیر/.test(text)) {
    return `${profile.name} در ${profile.city} است. برای آدرس دقیق‌تر می‌توانی همین‌جا بپرسی تا صاحب کسب‌وکار تکمیلش کند.`
  }

  if (/قیمت|هزینه|تعرفه|چقدر/.test(text)) {
    return `خدمات اصلی این‌هاست: ${profile.offerings}. قیمت نهایی را صاحب ${trade.label} تأیید می‌کند تا عدد نادرست نگویم.`
  }

  if (/نوبت|رزرو|وقت|میز/.test(text)) {
    const noun = profile.trade === "clinic" ? "نوبت ویزیت" : "رزرو"
    return `برای ${noun}، ساعت کاری این است: ${profile.hours}. درخواستت را با همین متن ثبت می‌کنم تا ${profile.name} تأیید کند.`
  }

  return `${profile.name} این کار را انجام می‌دهد: ${profile.offerings}. اگر جزئیات بیشتری می‌خواهی، بگو کدام بخش برایت مهم است.`
}

export function sampleQuestions(tradeId) {
  const shared = ["ساعت کاری چیست؟", "کجا هستید؟"]
  const extra = {
    shop: "این کالا را دارید؟",
    clinic: "چطور نوبت بگیرم؟",
    cafe: "میز خالی دارید؟",
    salon: "هزینه خدمت چقدر است؟",
    workshop: "زمان تحویل کار چقدر است؟",
  }
  return [...shared, extra[tradeId] ?? "چه خدماتی دارید؟"]
}
