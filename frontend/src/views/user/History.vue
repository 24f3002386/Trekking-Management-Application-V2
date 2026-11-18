<template>
  <div>
    <h4 class="mb-3">Trekking History</h4>
    <div class="card card-tma">
      <div class="table-responsive">
        <table class="table table-tma align-middle mb-0">
          <thead><tr><th>Trek</th><th>Location</th><th>Trek Dates</th><th>Booking Date</th><th>Status</th></tr></thead>
          <tbody>
            <tr v-for="b in history" :key="b.id">
              <td>{{ b.trek_name }}</td>
              <td>{{ b.location }}</td>
              <td>{{ b.start_date }} to {{ b.end_date }}</td>
              <td>{{ b.booking_date }}</td>
              <td><StatusBadge :status="b.status" /></td>
            </tr>
            <tr v-if="history.length === 0"><td colspan="5" class="text-center text-secondary-tma">No history yet</td></tr>
          </tbody>
        </table>
      </div>
    </div>
    <p class="small text-secondary-tma mt-2">Download your full history as CSV from the dashboard.</p>
  </div>
</template>

<script>
import api from '../../api'
import StatusBadge from '../../components/StatusBadge.vue'

export default {
  components: { StatusBadge },
  data() {
    return { bookings: [] }
  },
  computed: {
    history() {
      return this.bookings.filter((b) => b.status !== 'Booked')
    }
  },
  async mounted() {
    const res = await api.get('/user/bookings')
    this.bookings = res.data
  }
}
</script>
