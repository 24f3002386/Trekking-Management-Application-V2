<template>
  <div class="d-flex flex-column min-vh-100">
    <nav class="navbar navbar-expand-lg navbar-tma">
      <div class="container">
        <router-link class="navbar-brand" :to="home">🏔️ TrekMate</router-link>
        <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navMenu">
          <span class="navbar-toggler-icon"></span>
        </button>
        <div class="collapse navbar-collapse" id="navMenu">
          <ul class="navbar-nav me-auto">
            <li class="nav-item" v-for="link in links" :key="link.to">
              <router-link class="nav-link" :to="link.to">{{ link.label }}</router-link>
            </li>
          </ul>
          <span class="badge badge-role rounded-pill me-3">{{ user.role.toUpperCase() }}</span>
          <span class="text-light me-3">{{ user.name }}</span>
          <button class="btn btn-outline-tma btn-sm" @click="logoutUser">Logout</button>
        </div>
      </div>
    </nav>

    <div class="container py-4 flex-grow-1">
      <router-view :key="$route.fullPath" />
    </div>

    <footer class="footer-tma text-center">
      <div class="container">
        <small>TrekMate Trek Management Application &copy; 2026 · "{{ quote }}"</small>
      </div>
    </footer>
  </div>
</template>

<script>
import { getUser, logout } from '../auth'

// Menu links for each role
const menus = {
  admin: [
    { label: 'Dashboard', to: '/admin/dashboard' },
    { label: 'Treks', to: '/admin/treks' },
    { label: 'Trek Staff', to: '/admin/staff' },
    { label: 'Users (Trekkers)', to: '/admin/users' },
    { label: 'Bookings', to: '/admin/bookings' },
    { label: 'Reports', to: '/admin/reports' }
  ],
  staff: [{ label: 'Dashboard', to: '/staff/dashboard' }],
  user: [
    { label: 'Dashboard', to: '/user/dashboard' },
    { label: 'Browse Treks', to: '/user/treks' },
    { label: 'My Bookings', to: '/user/bookings' },
    { label: 'History', to: '/user/history' },
    { label: 'Profile', to: '/user/profile' }
  ]
}

const quotes = [
  'The mountains are calling and I must go.',
  'Every summit is earned one step at a time.',
  "It's not the mountain we conquer, but ourselves.",
  'The best view comes after the hardest climb.',
  'Trek far, dream big, leave only footprints.',
  'In every walk with nature, one receives far more than they seek.'
]

export default {
  data() {
    const user = getUser()
    return {
      user: user,
      links: menus[user.role],
      home: '/' + user.role + '/dashboard',
      quote: quotes[Math.floor(Math.random() * quotes.length)]
    }
  },
  methods: {
    logoutUser() {
      logout()
      this.$router.push('/login')
    }
  }
}
</script>
