import { ref } from "vue"

const theme = ref(document.documentElement.dataset.theme === "dark" ? "dark" : "light")

function apply(next) {
  theme.value = next
  document.documentElement.dataset.theme = next
  localStorage.setItem("vamo.theme", next)
}

export function useTheme() {
  function toggle() {
    apply(theme.value === "dark" ? "light" : "dark")
  }

  return { theme, toggle }
}
