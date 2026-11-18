<template>
  <div>
    <h4 class="mb-3">My Assigned Treks</h4>
    <table class="table table-bordered bg-white align-middle">
      <thead class="table-dark">
        <tr><th>Trek</th><th>Location</th><th>Dates</th><th>Registered Users</th><th>Slots Left</th><th>Status</th><th>Action</th></tr>
      </thead>
      <tbody>
        <tr v-for="t in treks" :key="t.id">
          <td>{{ t.name }}</td>
          <td>{{ t.location }}</td>
          <td>{{ t.start_date }} to {{ t.end_date }}</td>
          <td>{{ t.participants }}</td>
          <td>{{ t.slots }}</td>
          <td><StatusBadge :status="t.status" /></td>
          <td><router-link :to="'/staff/treks/' + t.id" class="btn btn-sm btn-primary">Manage</router-link></td>
        </tr>
        <tr v-if="treks.length === 0"><td colspan="7" class="text-center text-muted">No treks are assigned to you yet</td></tr>
      </tbody>
    </table>
  </div>
</template>

<script>
import api from '../../api'
import StatusBadge from '../../components/StatusBadge.vue'

export default {
  components: { StatusBadge },
  data() {
    return { treks: [] }
  },
  async mounted() {
    const res = await api.get('/staff/treks')
    this.treks = res.data
  }
}
</script>
