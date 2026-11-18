<template>
  <div>
    <div class="tma-hero mb-4 d-flex flex-wrap justify-content-between align-items-center gap-3">
      <div>
        <h2 class="mb-1">Welcome, {{ user.name }}!</h2>
        <p>Find your next trek, book a slot, and track your adventures.</p>
      </div>
      <button class="btn btn-tma" :disabled="exporting" @click="exportCsv">
        {{ exporting ? 'Preparing CSV...' : 'Export booking history (CSV)' }}
      </button>
    </div>

    <h5 class="mb-3">Available treks</h5>
    <div class="row g-3 mb-4">
      <div class="col-md-6 col-lg-4" v-for="t in treks" :key="t.id">
        <TrekCard :trek="t" @booked="loadData" />
      </div>
      <p v-if="treks.length === 0" class="text-secondary-tma">No treks available right now.</p>
    </div>

    <h5 class="mb-3">My booked treks</h5>
    <div class="card card-tma">
      <div class="table-responsive">
        <table class="table table-tma align-middle mb-0">
          <thead><tr><th>Trek</th><th>Location</th><th>Trek Dates</th><th>Booking Status</th><th>Trek Status</th></tr></thead>
          <tbody>
            <tr v-for="b in bookedTreks" :key="b.id">
              <td>{{ b.trek_name }}</td>
              <td>{{ b.location }}</td>
              <td>{{ b.start_date }} to {{ b.end_date }}</td>
              <td><StatusBadge :status="b.status" /></td>
              <td><StatusBadge :status="b.trek_status" /></td>
            </tr>
            <tr v-if="bookedTreks.length === 0"><td colspan="5" class="text-center text-secondary-tma">You have no booked treks</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../../api'
import { getUser } from '../../auth'
import { exportBookingsCsv } from '../../export'
import TrekCard from '../../components/TrekCard.vue'
import StatusBadge from '../../components/StatusBadge.vue'

export default {
  components: { TrekCard, StatusBadge },
  data() {
    return { user: getUser(), treks: [], bookings: [], exporting: false }
  },
  computed: {
    bookedTreks() {
      return this.bookings.filter((b) => b.status === 'Booked')
    }
  },
  mounted() {
    this.loadData()
  },
  methods: {
    async loadData() {
      const [treks, bookings] = await Promise.all([api.get('/user/treks'), api.get('/user/bookings')])
      this.treks = treks.data
      this.bookings = bookings.data
    },
    async exportCsv() {
      this.exporting = true
      try {
        await exportBookingsCsv()
      } catch (e) {
        alert('Export failed. Please try again.')
      } finally {
        this.exporting = false
      }
    }
  }
}
</script>
