import { createRouter, createWebHistory } from 'vue-router'
import { getUser } from '../auth'

import Login from '../views/Login.vue'
import Register from '../views/Register.vue'
import AppLayout from '../components/AppLayout.vue'

import AdminDashboard from '../views/admin/AdminDashboard.vue'
import AdminTreks from '../views/admin/AdminTreks.vue'
import AdminStaff from '../views/admin/AdminStaff.vue'
import AdminUsers from '../views/admin/AdminUsers.vue'
import AdminBookings from '../views/admin/AdminBookings.vue'
import AdminReports from '../views/admin/AdminReports.vue'

import StaffDashboard from '../views/staff/StaffDashboard.vue'
import StaffTrek from '../views/staff/StaffTrek.vue'

import UserDashboard from '../views/user/UserDashboard.vue'
import BrowseTreks from '../views/user/BrowseTreks.vue'
import MyBookings from '../views/user/MyBookings.vue'
import History from '../views/user/History.vue'
import Profile from '../views/user/Profile.vue'

const routes = [
  { path: '/login', component: Login },
  { path: '/register', component: Register },
  {
    path: '/',
    component: AppLayout,
    children: [
      { path: 'admin/dashboard', component: AdminDashboard, meta: { role: 'admin' } },
      { path: 'admin/treks', component: AdminTreks, meta: { role: 'admin' } },
      { path: 'admin/staff', component: AdminStaff, meta: { role: 'admin' } },
      { path: 'admin/users', component: AdminUsers, meta: { role: 'admin' } },
      { path: 'admin/bookings', component: AdminBookings, meta: { role: 'admin' } },
      { path: 'admin/reports', component: AdminReports, meta: { role: 'admin' } },

      { path: 'staff/dashboard', component: StaffDashboard, meta: { role: 'staff' } },
      { path: 'staff/treks/:id', component: StaffTrek, meta: { role: 'staff' } },

      { path: 'user/dashboard', component: UserDashboard, meta: { role: 'user' } },
      { path: 'user/treks', component: BrowseTreks, meta: { role: 'user' } },
      { path: 'user/bookings', component: MyBookings, meta: { role: 'user' } },
      { path: 'user/history', component: History, meta: { role: 'user' } },
      { path: 'user/profile', component: Profile, meta: { role: 'user' } }
    ]
  },
  { path: '/:pathMatch(.*)*', redirect: '/' }
]

const router = createRouter({ history: createWebHistory(), routes })

// Role based page protection
router.beforeEach((to) => {
  const user = getUser()
  if (to.path === '/') {
    return user ? '/' + user.role + '/dashboard' : '/login'
  }
  if (to.meta.role && (!user || user.role !== to.meta.role)) {
    return '/login'
  }
})

export default router
