<template>
  <div class="card card-tma">
    <div class="table-responsive">
      <table class="table table-tma align-middle mb-0">
        <thead>
          <tr><th>ID</th><th>Name</th><th>Email</th><th>Contact</th><th>Status</th><th>Action</th></tr>
        </thead>
        <tbody>
          <tr v-for="p in people" :key="p.id">
            <td>{{ p.id }}</td>
            <td>{{ p.name }}</td>
            <td>{{ p.email }}</td>
            <td>{{ p.contact }}</td>
            <td><StatusBadge :status="p.status" /></td>
            <td>
              <button v-if="p.status === 'active'" class="btn btn-sm btn-danger" @click="$emit('toggle', p)">Blacklist</button>
              <button v-else class="btn btn-sm btn-outline-tma" @click="$emit('toggle', p)">Whitelist</button>
            </td>
          </tr>
          <tr v-if="people.length === 0"><td colspan="6" class="text-center text-secondary-tma">Nothing found</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
import StatusBadge from './StatusBadge.vue'

export default {
  components: { StatusBadge },
  props: ['people'],
  emits: ['toggle']
}
</script>
