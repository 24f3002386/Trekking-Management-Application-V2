<template>
  <div>
    <h4 class="mb-3">Users (Trekkers)</h4>
    <input v-model="search" @input="loadUsers" class="form-control mb-3" placeholder="Search users by name or email..." />
    <PeopleTable :people="users" @toggle="toggleStatus" />
    <p class="small text-muted">Blacklisted users cannot login or book treks.</p>
  </div>
</template>

<script>
import api from '../../api'
import PeopleTable from '../../components/PeopleTable.vue'

export default {
  components: { PeopleTable },
  data() {
    return { users: [], search: '' }
  },
  mounted() {
    this.loadUsers()
  },
  methods: {
    async loadUsers() {
      const res = await api.get('/admin/users', { params: { q: this.search } })
      this.users = res.data
    },
    async toggleStatus(person) {
      await api.put('/admin/people/' + person.id + '/status')
      this.loadUsers()
    }
  }
}
</script>
