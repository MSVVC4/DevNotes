const format = new Intl.DateTimeFormat('ru-RU', { day: 'numeric', month: 'long', year: 'numeric' })

export default function formatDate(date) {
  return date && !Number.isNaN(date.getTime()) ? format.format(date).replace(/\sг\.$/, '') : ''
}
