import { createRouter, createWebHistory } from "vue-router"
import { useBusinessStore } from "../stores/business"
import AccountView from "../views/AccountView.vue"
import DeskView from "../views/DeskView.vue"
import HomeView from "../views/HomeView.vue"
import PostView from "../views/PostView.vue"
import PublicAssistant from "../views/PublicAssistant.vue"
import StudioView from "../views/StudioView.vue"

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: "/", name: "home", component: HomeView },
    { path: "/studio", name: "studio", component: StudioView },
    { path: "/desk", name: "desk", component: DeskView, meta: { requiresReady: true } },
    { path: "/blog/:slug", name: "post", component: PostView },
    { path: "/account", name: "account", component: AccountView },
    { path: "/a/:slug", name: "assistant", component: PublicAssistant },
  ],
  scrollBehavior(to, from, saved) {
    if (saved) return saved
    if (to.hash) return { el: to.hash, behavior: "smooth", top: 84 }
    return { top: 0, behavior: "smooth" }
  },
})

router.beforeEach((to) => {
  if (!to.meta.requiresReady) return true
  const business = useBusinessStore()
  if (business.ready) return true
  return { name: "studio" }
})

export default router
