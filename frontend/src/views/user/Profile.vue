<template>
  <div style="max-width: 500px">
    <h4 class="mb-3">My Profile</h4>
    <form class="card card-body" @submit.prevent="saveProfile">
      <div class="mb-3">
        <label class="form-label">Email</label>
        <input :value="profile.email" class="form-control" disabled />
      </div>
      <div class="mb-3">
        <label class="form-label">Full Name</label>
        <input v-model="profile.name" class="form-control" required />
      </div>
      <div class="mb-3">
        <label class="form-label">Contact Number</label>
        <input v-model="profile.contact" type="tel" class="form-control" required />
      </div>
      <button class="btn btn-success">Save Profile</button>
    </form>
  </div>
</template>

<script>
import api from '../../api'

export default {
  data() {
    return { profile: { name: '', email: '', contact: '' } }
  },
  async mounted() {
    const res = await api.get('/profile')
    this.profile = res.data
  },
  methods: {
    async saveProfile() {
      const res = await api.put('/profile', { name: this.profile.name, contact: this.profile.contact })
      localStorage.setItem('user', JSON.stringify(res.data.user))
      alert(res.data.message)
    }
  }
}
</script>
