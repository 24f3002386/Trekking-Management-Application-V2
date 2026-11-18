import axios from 'axios'

// Same origin: Vue CLI proxies /api to Flask (see vue.config.js)
const api = axios.create({ baseURL: '/api' })

// send the token with every request
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = 'Bearer ' + token
  }
  return config
})

// show backend error messages, and logout when the token is not valid
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (!error.response) {
      alert('Cannot reach the server. Is the backend running?')
      return Promise.reject(error)
    }
    const data = error.response.data
    if (error.response.status === 401 && error.config.url !== '/login') {
      localStorage.clear()
      window.location = '/login'
    } else {
      alert(data.error || data.msg || 'Something went wrong')
    }
    return Promise.reject(error)
  }
)

export default api
