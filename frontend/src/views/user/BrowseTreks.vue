<template>
  <div>
    <h4 class="mb-3">Browse Treks</h4>

    <form class="row g-2 mb-4" @submit.prevent="loadTreks">
      <div class="col-md-3"><input v-model="filters.q" class="form-control" placeholder="Search trek name..." /></div>
      <div class="col-md-2">
        <select v-model="filters.difficulty" class="form-select">
          <option value="">All difficulty</option>
          <option>Easy</option>
          <option>Moderate</option>
          <option>Hard</option>
        </select>
      </div>
      <div class="col-md-3"><input v-model="filters.location" class="form-control" placeholder="Location" /></div>
      <div class="col-md-2"><input v-model="filters.max_duration" type="number" min="1" class="form-control" placeholder="Max days" /></div>
      <div class="col-md-2 d-flex gap-2">
        <button class="btn btn-primary">Search</button>
        <button type="button" class="btn btn-secondary" @click="resetFilters">Reset</button>
      </div>
    </form>

    <div class="row g-3">
      <div class="col-md-4" v-for="t in treks" :key="t.id">
        <TrekCard :trek="t" @booked="loadTreks" />
      </div>
      <p v-if="treks.length === 0" class="text-muted">No treks found.</p>
    </div>
  </div>
</template>

<script>
import api from '../../api'
import TrekCard from '../../components/TrekCard.vue'

export default {
  components: { TrekCard },
  data() {
    return { treks: [], filters: { q: '', difficulty: '', location: '', max_duration: '' } }
  },
  mounted() {
    this.loadTreks()
  },
  methods: {
    async loadTreks() {
      const res = await api.get('/user/treks', { params: this.filters })
      this.treks = res.data
    },
    resetFilters() {
      this.filters = { q: '', difficulty: '', location: '', max_duration: '' }
      this.loadTreks()
    }
  }
}
</script>
