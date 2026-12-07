export const trades = [
  {
    id: "shop",
    label: "مغازه",
    hint: "پوشاک، خواربار، ابزار",
    promise: "موجودی، قیمت و ساعت را برای مشتری تکرار نمی‌کنی.",
  },
  {
    id: "clinic",
    label: "مطب",
    hint: "پزشک، دندان، درمان",
    promise: "نوبت، آمادگی ویزیت و قوانین مطب را آرام توضیح می‌دهد.",
  },
  {
    id: "cafe",
    label: "کافه",
    hint: "منو، میز، سفارش",
    promise: "منو و فضای کافه را با لحن خودت معرفی می‌کند.",
  },
  {
    id: "salon",
    label: "سالن",
    hint: "زیبایی، اصلاح، خدمات",
    promise: "خدمات و زمان خالی را بدون شلوغی پاسخ می‌دهد.",
  },
  {
    id: "workshop",
    label: "کارگاه",
    hint: "تعمیر، ساخت، سفارش",
    promise: "نوع کار، زمان تحویل و محدوده خدمات را روشن می‌گوید.",
  },
]

export const tones = [
  { id: "warm", label: "صمیمی", line: "مثل همکار کنار پیشخوان حرف می‌زند." },
  { id: "calm", label: "آرام و دقیق", line: "کوتاه، روشن و بدون عجله پاسخ می‌دهد." },
  { id: "formal", label: "رسمی", line: "محترمانه و مرتب، مناسب مراجعه‌های جدی." },
]

export const steps = [
  {
    title: "کسب‌وکار را بگو",
    text: "نوع کار، نام، شهر، لحن و خدماتی که واقعاً ارائه می‌دهی.",
  },
  {
    title: "دستیار شکل می‌گیرد",
    text: "وَمو از همان پاسخ‌ها یک شخصیت ثابت برای مشتری می‌سازد.",
  },
  {
    title: "پشت میز می‌نشیند",
    text: "سؤال‌های تکراری ساعت، آدرس، خدمات و نوبت را خودش جواب می‌دهد.",
  },
]

export function tradeById(id) {
  return trades.find((item) => item.id === id) ?? trades[0]
}

export function toneById(id) {
  return tones.find((item) => item.id === id) ?? tones[0]
}
