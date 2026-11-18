<template>
  <div class="auth-wrapper">
    <div class="auth-card">
      <h1 class="text-center mb-1">🏔️ TrekMate</h1>
      <p class="text-center text-secondary-tma mb-4">Sign in to your account</p>
      <form @submit.prevent="login">
        <div class="mb-3">
          <label class="form-label">Email</label>
          <input v-model="form.email" type="email" class="form-control" required autofocus />
        </div>
        <div class="mb-4">
          <label class="form-label">Password</label>
          <input v-model="form.password" type="password" class="form-control" required />
        </div>
        <button class="btn btn-tma w-100 mb-3">Login</button>
      </form>
      <p class="text-center text-secondary-tma mb-1">Don't have an account?</p>
      <div class="d-grid">
        <router-link to="/register" class="btn btn-outline-tma">Register as Trekker</router-link>
      </div>
      <hr class="my-3" />
      <p class="text-center text-secondary-tma small mb-0">Trek staff accounts are created by the admin.</p>
    </div>
  </div>
</template>

<script>
import api from '../api'
import { saveLogin } from '../auth'

export default {
  data() {
    return { form: { email: '', password: '' } }
  },
  methods: {
    async login() {
      const res = await api.post('/login', this.form)
      saveLogin(res.data.token, res.data.user)
      this.$router.push('/')
    }
  }
}
</script>
