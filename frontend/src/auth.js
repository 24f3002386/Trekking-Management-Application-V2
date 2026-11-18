// Small helpers to keep the logged in user in localStorage

export function getUser() {
  return JSON.parse(localStorage.getItem('user'))
}

export function saveLogin(token, user) {
  localStorage.setItem('token', token)
  localStorage.setItem('user', JSON.stringify(user))
}

export function logout() {
  localStorage.clear()
}
