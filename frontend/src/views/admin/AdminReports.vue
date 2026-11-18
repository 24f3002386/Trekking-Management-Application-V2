<template>
  <div>
    <h4 class="mb-3">📈 Reports &amp; Trekking Statistics</h4>

    <div class="row g-3 mb-4">
      <div class="col-6 col-md-3" v-for="card in cards" :key="card.label">
        <div class="stat-card">
          <div class="stat-number">{{ card.value }}</div>
          <div class="stat-label">{{ card.label }}</div>
        </div>
      </div>
    </div>

    <div class="row g-3">
      <div class="col-lg-6">
        <div class="card card-tma h-100">
          <div class="tma-card-header"><h5 class="mb-0">🏆 Popular Treks</h5></div>
          <div class="table-responsive">
            <table class="table table-tma mb-0">
              <thead><tr><th>#</th><th>Trek</th><th>Location</th><th>Bookings</th></tr></thead>
              <tbody>
                <tr v-for="(t, i) in report.popular_treks" :key="t.name + i">
                  <td>{{ i + 1 }}</td><td>{{ t.name }}</td><td>{{ t.location }}</td><td>{{ t.bookings }}</td>
                </tr>
                <tr v-if="!report.popular_treks || report.popular_treks.length === 0">
                  <td colspan="4" class="text-center text-secondary-tma">No bookings yet</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>

      <div class="col-lg-6">
        <div class="card card-tma mb-3">
          <div class="tma-card-header"><h5 class="mb-0">🗺️ Treks by Status</h5></div>
          <table class="table table-tma mb-0">
            <tbody>
              <tr v-for="(count, status) in report.treks_by_status" :key="'s' + status">
                <td><StatusBadge :status="status" /></td><td>{{ count }}</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="card card-tma mb-3">
          <div class="tma-card-header"><h5 class="mb-0">🧭 Treks by Difficulty</h5></div>
          <table class="table table-tma mb-0">
            <tbody>
              <tr v-for="(count, level) in report.treks_by_difficulty" :key="'d' + level">
                <td>{{ level }}</td><td>{{ count }}</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="card card-tma">
          <div class="tma-card-header"><h5 class="mb-0">🎫 Bookings by Status</h5></div>
          <table class="table table-tma mb-0">
            <tbody>
              <tr v-for="(count, status) in report.bookings_by_status" :key="'b' + status">
                <td><StatusBadge :status="status" /></td><td>{{ count }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../../api'
import StatusBadge from '../../components/StatusBadge.vue'

export default {
  components: { StatusBadge },
  data() {
    return { report: {} }
  },
  computed: {
    cards() {
      const r = this.report
      const sum = (obj) => Object.values(obj || {}).reduce((a, b) => a + b, 0)
      return [
        { label: 'Treks Conducted', value: r.completed_treks || 0 },
        { label: 'Unique Trekkers', value: r.unique_trekkers || 0 },
        { label: 'Total Treks', value: sum(r.treks_by_status) },
        { label: 'Total Bookings', value: sum(r.bookings_by_status) }
      ]
    }
  },
  async mounted() {
    const res = await api.get('/admin/reports')
    this.report = res.data
  }
}
</script>
