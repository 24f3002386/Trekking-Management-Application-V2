<template>
  <div>
    <div class="d-flex justify-content-between align-items-center mb-3">
      <h4 class="mb-0">Trek Staff</h4>
      <button class="btn btn-primary" @click="showForm = !showForm">+ Add New Staff</button>
    </div>

    <form v-if="showForm" class="card card-body mb-3" @submit.prevent="createStaff">
      <div class="row g-2">
        <div class="col-md-3"><input v-model="form.name" class="form-control" placeholder="Full name" required /></div>
        <div class="col-md-3"><input v-model="form.email" type="email" class="form-control" placeholder="Email" required /></div>
        <div class="col-md-3"><input v-model="form.contact" type="tel" class="form-control" placeholder="Contact number" required /></div>
        <div class="col-md-3"><input v-model="form.password" type="password" minlength="4" class="form-control" placeholder="Password" required /></div>
      </div>
      <div class="mt-3">
        <button class="btn btn-success me-2">Create Staff</button>
        <button type="button" class="btn btn-danger" @click="showForm = false">Cancel</button>
      </div>
    </form>

    <input v-model="search" @input="loadStaff" class="form-control mb-3" placeholder="Search staff by name or email..." />
    <PeopleTable :people="staff" @toggle="toggleStatus" />
    <p class="small text-muted">Blacklisted staff cannot login or access the system.</p>
  </div>
</template>

<script>
import api from '../../api'
import PeopleTable from '../../components/PeopleTable.vue'

export default {
  components: { PeopleTable },
  data() {
    return { staff: [], search: '', showForm: false, form: { name: '', email: '', contact: '', password: '' } }
  },
  mounted() {
    this.loadStaff()
  },
  methods: {
    async loadStaff() {
      const res = await api.get('/admin/staff', { params: { q: this.search } })
      this.staff = res.data
    },
    async createStaff() {
      const res = await api.post('/admin/staff', this.form)
      alert(res.data.message)
      this.form = { name: '', email: '', contact: '', password: '' }
      this.showForm = false
      this.loadStaff()
    },
    async toggleStatus(person) {
      await api.put('/admin/people/' + person.id + '/status')
      this.loadStaff()
    }
  }
}
</script>
