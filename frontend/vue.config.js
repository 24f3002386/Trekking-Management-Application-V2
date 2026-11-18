const { defineConfig } = require('@vue/cli-service')

// Vue CLI dev server: the browser calls /api, and this proxy forwards it to Flask.
// Same origin, so no CORS handling is needed in the browser.
module.exports = defineConfig({
  transpileDependencies: true,
  devServer: {
    port: 5173,
    proxy: {
      '/api': { target: 'http://localhost:5000', changeOrigin: true }
    }
  }
})
