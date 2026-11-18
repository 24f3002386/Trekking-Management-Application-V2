<template>
  <div>
    <h2 class="mb-4">Welcome, {{ name }}</h2>

    <div class="row g-3 mb-4">
      <div class="col-6 col-md-3" v-for="card in cards" :key="card.label">
        <div class="stat-card">
          <div class="stat-number">{{ card.value }}</div>
          <div class="stat-label">{{ card.label }}</div>
        </div>
      </div>
    </div>

    <div class="card card-tma p-3">
      <h5 class="mb-3">📊 Recent Bookings</h5>
      <div class="table-responsive">
        <table class="table table-tma align-middle mb-0">
          <thead><tr><th>Booking ID</th><th>User</th><th>Trek</th><th>Status</th></tr></thead>
          <tbody>
            <tr v-for="b in recent" :key="b.id">
              <td>B{{ String(b.id).padStart(3, '0') }}</td>
              <td>{{ b.user_name }}</td>
              <td>{{ b.trek_name }}</td>
              <td><StatusBadge :status="b.status" /></td>
            </tr>
            <tr v-if="recent.length === 0"><td colspan="4" class="text-center text-secondary-tma">No bookings yet</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../../api'
import { getUser } from '../../auth'
import StatusBadge from '../../components/StatusBadge.vue'

export default {
  components: { StatusBadge },
  data() {
    return { name: getUser().name, cards: [], recent: [] }
  },
  async mounted() {
    const [dash, bookings] = await Promise.all([
      api.get('/admin/dashboard'),
      api.get('/admin/bookings')
    ])
    this.cards = [
      { label: 'Total Treks', value: dash.data.total_treks },
      { label: 'Trekkers', value: dash.data.total_users },
      { label: 'Trek Staff', value: dash.data.total_staff },
      { label: 'Bookings', value: dash.data.total_bookings }
    ]
    this.recent = bookings.data.slice(0, 5)
  }
}
</script>
