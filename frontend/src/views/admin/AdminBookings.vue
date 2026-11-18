<template>
  <div>
    <h4 class="mb-3">All Bookings</h4>
    <table class="table table-bordered bg-white">
      <thead class="table-dark">
        <tr><th>Booking ID</th><th>User</th><th>Trek</th><th>Trek Dates</th><th>Booking Date</th><th>Status</th></tr>
      </thead>
      <tbody>
        <tr v-for="b in bookings" :key="b.id">
          <td>{{ b.id }}</td>
          <td>{{ b.user_name }}</td>
          <td>{{ b.trek_name }}</td>
          <td>{{ b.start_date }} to {{ b.end_date }}</td>
          <td>{{ b.booking_date }}</td>
          <td><StatusBadge :status="b.status" /></td>
        </tr>
        <tr v-if="bookings.length === 0"><td colspan="6" class="text-center text-muted">No bookings yet</td></tr>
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
    return { bookings: [] }
  },
  async mounted() {
    const res = await api.get('/admin/bookings')
    this.bookings = res.data
  }
}
</script>
