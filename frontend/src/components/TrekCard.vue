<template>
  <div class="card card-tma h-100">
    <div class="tma-card-header">
      <h5 class="mb-0">{{ trek.name }}</h5>
    </div>
    <div class="card-body">
      <p class="mb-1">📍 {{ trek.location }} · {{ trek.difficulty }}</p>
      <p class="mb-1">⏱ {{ trek.duration }} days · {{ trek.start_date }} to {{ trek.end_date }}</p>
      <p class="mb-2">🪑 {{ trek.slots }} slots left</p>
      <StatusBadge :status="trek.status" />
    </div>
    <div class="card-footer bg-white border-0 pb-3">
      <button v-if="trek.status === 'Open' && trek.slots > 0" class="btn btn-tma w-100" @click="book">Book Trek</button>
      <button v-else class="btn btn-secondary w-100" disabled>Not Available</button>
    </div>
  </div>
</template>

<script>
import api from '../api'
import StatusBadge from './StatusBadge.vue'

export default {
  components: { StatusBadge },
  props: ['trek'],
  emits: ['booked'],
  methods: {
    async book() {
      const res = await api.post('/user/bookings', { trek_id: this.trek.id })
      alert(res.data.message)
      this.$emit('booked')
    }
  }
}
</script>
