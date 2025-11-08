import { createRouter, createWebHistory } from 'vue-router'
import LeadsList from '../components/LeadsList.vue'
import LeadDetails from '../components/LeadDetails.vue'
import ContactsList from '../components/ContactsList.vue'
import NotesList from '../components/NotesList.vue'
import Reminders from '../components/Reminders.vue'
import Correspondence from '../components/Correspondence.vue'
import Login from '../components/Login.vue'
import { useUserStore } from '../store/user'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: LeadsList },
    { path: '/leads/:id', component: LeadDetails, props: true },
    { path: '/contacts', component: ContactsList },
    { path: '/leads/:id/notes', component: NotesList, props: true },
    { path: '/reminders', component: Reminders },
    { path: '/correspondence', component: Correspondence },
    { path: '/login', component: Login }
  ]
})

router.beforeEach((to, from, next) => {
  const publicPages = ['/login']
  const authRequired = !publicPages.includes(to.path)
  const user = useUserStore()
  if (authRequired && !user.isAuthenticated) return next('/login')
  next()
})

export default router
