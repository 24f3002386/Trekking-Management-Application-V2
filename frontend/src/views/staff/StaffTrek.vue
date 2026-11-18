<template>
  <div v-if="trek">
    <router-link to="/staff/dashboard" class="btn btn-sm btn-secondary mb-3">Back to My Treks</router-link>

    <div class="row g-3">
      <div class="col-md-5">
        <div class="card shadow-sm">
          <div class="tma-card-header"><h5 class="mb-0">{{ trek.name }}</h5></div>
          <div class="card-body">
            <p class="mb-1">Location: {{ trek.location }}</p>
            <p class="mb-1">Difficulty: {{ trek.difficulty }}</p>
            <p class="mb-1">Duration: {{ trek.duration }} days</p>
            <p class="mb-1">Dates: {{ trek.start_date }} to {{ trek.end_date }}</p>
            <p class="mb-3">Status: <StatusBadge :status="trek.status" /></p>

            <form v-if="canEdit" @submit.prevent="updateTrek">
              <label class="form-label">Available Slots</label>
              <input v-model="slots" type="number" min="0" class="form-control mb-2" required />
              <label class="form-label">Trek Status</label>
              <select v-model="status" class="form-select mb-3">
                <option>Open</option>
                <option>Closed</option>
              </select>
              <button class="btn btn-primary">Update Trek</button>
            </form>

            <div class="mt-3">
              <button v-if="['Approved', 'Open', 'Closed'].includes(trek.status)" class="btn btn-primary me-2" @click="startTrek">Mark as Started</button>
              <button v-if="trek.status === 'Started'" class="btn btn-success" @click="completeTrek">Mark as Completed</button>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-7">
        <h5>Registered Users ({{ participants.length }})</h5>
        <table class="table table-bordered bg-white align-middle">
          <thead class="table-dark">
            <tr><th>#</th><th>Name</th><th>Email</th><th>Booking Date</th><th>Action</th></tr>
          </thead>
          <tbody>
            <tr v-for="(p, index) in participants" :key="p.id">
              <td>{{ index + 1 }}</td>
              <td>{{ p.user_name }}</td>
              <td>{{ p.user_email }}</td>
              <td>{{ p.booking_date }}</td>
              <td><button class="btn btn-sm btn-danger" :disabled="!canEdit" @click="removeParticipant(p)">Remove</button></td>
            </tr>
            <tr v-if="participants.length === 0"><td colspan="5" class="text-center text-muted">No participants yet</td></tr>
          </tbody>
        </table>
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
    return { trek: null, participants: [], slots: 0, status: 'Open' }
  },
  computed: {
    canEdit() {
      return !['Started', 'Completed'].includes(this.trek.status)
    }
  },
  mounted() {
    this.loadTrek()
  },
  methods: {
    async loadTrek() {
      const res = await api.get('/staff/treks/' + this.$route.params.id + '/participants')
      this.trek = res.data.trek
      this.participants = res.data.participants
      this.slots = this.trek.slots
      this.status = this.trek.status === 'Closed' ? 'Closed' : 'Open'
    },
    async updateTrek() {
      const res = await api.put('/staff/treks/' + this.trek.id, { slots: this.slots, status: this.status })
      alert(res.data.message)
      this.loadTrek()
    },
    async startTrek() {
      await api.put('/staff/treks/' + this.trek.id + '/start')
      this.loadTrek()
    },
    async completeTrek() {
      if (confirm('Mark this trek as completed?')) {
        await api.put('/staff/treks/' + this.trek.id + '/complete')
        this.loadTrek()
      }
    },
    async removeParticipant(booking) {
      if (confirm('Remove ' + booking.user_name + ' from this trek?')) {
        await api.put('/staff/bookings/' + booking.id + '/remove')
        this.loadTrek()
      }
    }
  }
}
</script>
