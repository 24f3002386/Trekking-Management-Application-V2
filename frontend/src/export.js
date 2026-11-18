// Booking history CSV export (Celery job on the backend).
// The job runs in the background; this helper polls until the file is ready and downloads it.
import api from './api'

export function exportBookingsCsv() {
  return api.post('/user/export').then((res) => new Promise((resolve, reject) => {
    const taskId = res.data.task_id
    const timer = setInterval(async () => {
      const status = await api.get('/user/export/' + taskId)
      if (status.data.state === 'SUCCESS') {
        clearInterval(timer)
        const file = await api.get('/user/export/' + taskId + '/download', { responseType: 'blob' })
        const link = document.createElement('a')
        link.href = URL.createObjectURL(file.data)
        link.download = 'my_trekking_history.csv'
        link.click()
        alert('Your CSV export is ready and has been downloaded. A confirmation email was also sent.')
        resolve()
      } else if (status.data.state === 'FAILURE') {
        clearInterval(timer)
        reject(new Error('Export failed'))
      }
    }, 2000)
  }))
}
