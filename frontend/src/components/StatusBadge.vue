<template>
  <span class="badge" :class="'badge-' + String(status).toLowerCase()">{{ status }}</span>
</template>

<script>
// Colours are defined in assets/theme.css (same as the MAD1 TrekMate project)
export default {
  props: ['status']
}
</script>
