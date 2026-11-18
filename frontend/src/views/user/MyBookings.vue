<template>
  <div>
    <h4 class="mb-3">My Bookings</h4>
    <table class="table table-bordered bg-white align-middle">
      <thead class="table-dark">
        <tr><th>Trek</th><th>Location</th><th>Trek Dates</th><th>Booking Date</th><th>Booking Status</th><th>Trek Status</th><th>Action</th></tr>
      </thead>
      <tbody>
        <tr v-for="b in bookedTreks" :key="b.id">
          <td>{{ b.trek_name }}</td>
          <td>{{ b.location }}</td>
          <td>{{ b.start_date }} to {{ b.end_date }}</td>
          <td>{{ b.booking_date }}</td>
          <td><StatusBadge :status="b.status" /></td>
          <td><StatusBadge :status="b.trek_status" /></td>
          <td><button class="btn btn-sm btn-danger" :disabled="b.trek_status === 'Started'" @click="cancelBooking(b)">Cancel</button></td>
        </tr>
        <tr v-if="bookedTreks.length === 0"><td colspan="7" class="text-center text-muted">You have no active bookings</td></tr>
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
  computed: {
    bookedTreks() {
      return this.bookings.filter((b) => b.status === 'Booked')
    }
  },
  mounted() {
    this.loadBookings()
  },
  methods: {
    async loadBookings() {
      const res = await api.get('/user/bookings')
      this.bookings = res.data
    },
    async cancelBooking(booking) {
      if (confirm('Cancel booking for ' + booking.trek_name + '?')) {
        await api.put('/user/bookings/' + booking.id + '/cancel')
        this.loadBookings()
      }
    }
  }
}
</script>
