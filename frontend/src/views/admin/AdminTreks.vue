<template>
  <div>
    <div class="d-flex justify-content-between align-items-center mb-3">
      <h4 class="mb-0">Manage Treks</h4>
      <button class="btn btn-primary" @click="openForm(null)">+ Add New Trek</button>
    </div>

    <form v-if="showForm" class="card card-body mb-3" @submit.prevent="saveTrek">
      <h6>{{ editId ? 'Edit Trek' : 'New Trek' }}</h6>
      <div class="row g-2">
        <div class="col-md-4"><input v-model="form.name" class="form-control" placeholder="Trek name" required /></div>
        <div class="col-md-4"><input v-model="form.location" class="form-control" placeholder="Location" required /></div>
        <div class="col-md-4">
          <select v-model="form.difficulty" class="form-select" required>
            <option value="">Difficulty</option>
            <option>Easy</option>
            <option>Moderate</option>
            <option>Hard</option>
          </select>
        </div>
        <div class="col-md-4"><input v-model="form.duration" type="number" min="1" class="form-control" placeholder="Duration (days)" required /></div>
        <div class="col-md-4"><input v-model="form.slots" type="number" min="1" class="form-control" placeholder="Available slots" required /></div>
        <div class="col-md-4"><input v-model="form.start_date" type="date" class="form-control" required /></div>
      </div>
      <div class="mt-3">
        <button class="btn btn-success me-2">Save</button>
        <button type="button" class="btn btn-danger" @click="showForm = false">Cancel</button>
      </div>
    </form>

    <input v-model="search" @input="loadTreks" class="form-control mb-3" placeholder="Search treks by name or location..." />

    <table class="table table-bordered bg-white align-middle">
      <thead class="table-dark">
        <tr>
          <th>ID</th><th>Trek</th><th>Location</th><th>Difficulty</th><th>Days</th>
          <th>Slots</th><th>Start Date</th><th>Status</th><th>Assigned Staff</th><th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="t in treks" :key="t.id">
          <td>{{ t.id }}</td>
          <td>{{ t.name }}</td>
          <td>{{ t.location }}</td>
          <td>{{ t.difficulty }}</td>
          <td>{{ t.duration }}</td>
          <td>{{ t.slots }}</td>
          <td>{{ t.start_date }}</td>
          <td><StatusBadge :status="t.status" /></td>
          <td>
            <select class="form-select form-select-sm" :value="t.staff_id" @change="assignStaff(t, $event.target.value)">
              <option value="">-- Select staff --</option>
              <option v-for="s in activeStaff" :key="s.id" :value="s.id">{{ s.name }}</option>
            </select>
          </td>
          <td>
            <button class="btn btn-sm btn-primary me-1" @click="openForm(t)">Edit</button>
            <button class="btn btn-sm btn-danger" @click="deleteTrek(t)">Delete</button>
          </td>
        </tr>
        <tr v-if="treks.length === 0"><td colspan="10" class="text-center text-muted">No treks found</td></tr>
      </tbody>
    </table>
  </div>
</template>

<script>
import api from '../../api'
import StatusBadge from '../../components/StatusBadge.vue'

function emptyForm() {
  return { name: '', location: '', difficulty: '', duration: '', slots: '', start_date: '' }
}

export default {
  components: { StatusBadge },
  data() {
    return { treks: [], staff: [], search: '', showForm: false, editId: null, form: emptyForm() }
  },
  computed: {
    activeStaff() {
      return this.staff.filter((s) => s.status === 'active')
    }
  },
  mounted() {
    this.loadTreks()
    this.loadStaff()
  },
  methods: {
    async loadTreks() {
      const res = await api.get('/admin/treks', { params: { q: this.search } })
      this.treks = res.data
    },
    async loadStaff() {
      const res = await api.get('/admin/staff')
      this.staff = res.data
    },
    openForm(trek) {
      this.editId = trek ? trek.id : null
      this.form = trek ? { ...trek } : emptyForm()
      this.showForm = true
    },
    async saveTrek() {
      if (this.editId) {
        await api.put('/admin/treks/' + this.editId, this.form)
      } else {
        await api.post('/admin/treks', this.form)
      }
      this.showForm = false
      this.loadTreks()
    },
    async deleteTrek(trek) {
      if (confirm('Remove trek "' + trek.name + '"? Its bookings will also be removed.')) {
        await api.delete('/admin/treks/' + trek.id)
        this.loadTreks()
      }
    },
    async assignStaff(trek, staffId) {
      if (!staffId) return
      await api.put('/admin/treks/' + trek.id + '/assign', { staff_id: Number(staffId) })
      this.loadTreks()
    }
  }
}
</script>
