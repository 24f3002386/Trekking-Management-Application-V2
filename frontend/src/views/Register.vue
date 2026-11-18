<template>
  <div class="auth-wrapper">
    <div class="auth-card">
      <h1 class="text-center mb-1">🏔️ TrekMate</h1>
      <p class="text-center text-secondary-tma mb-4">Create your trekker account</p>
      <form @submit.prevent="register">
        <div class="mb-3">
          <label class="form-label">Full Name</label>
          <input v-model="form.name" type="text" class="form-control" required />
        </div>
        <div class="mb-3">
          <label class="form-label">Email</label>
          <input v-model="form.email" type="email" class="form-control" required />
        </div>
        <div class="mb-3">
          <label class="form-label">Contact Number</label>
          <input v-model="form.contact" type="tel" class="form-control" required />
        </div>
        <div class="mb-3">
          <label class="form-label">Password</label>
          <input v-model="form.password" type="password" class="form-control" minlength="4" required />
        </div>
        <div class="mb-4">
          <label class="form-label">Confirm Password</label>
          <input v-model="confirmPassword" type="password" class="form-control" required />
        </div>
        <button class="btn btn-tma w-100">Register</button>
      </form>
      <p class="text-center mt-3 mb-0">
        Already have an account? <router-link to="/login">Login here</router-link>
      </p>
    </div>
  </div>
</template>

<script>
import api from '../api'

export default {
  data() {
    return {
      form: { name: '', email: '', contact: '', password: '' },
      confirmPassword: ''
    }
  },
  methods: {
    async register() {
      if (this.form.password !== this.confirmPassword) {
        alert('Passwords do not match')
        return
      }
      const res = await api.post('/register', this.form)
      alert(res.data.message)
      this.$router.push('/login')
    }
  }
}
</script>
