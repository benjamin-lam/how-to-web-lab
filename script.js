const form = document.querySelector('#contact-form');
const status = document.querySelector('#form-status');

if (form && status) {
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    form.reset();
    status.textContent = status.dataset.done || 'Demo abgeschlossen: Es wurde nichts versendet oder gespeichert.';
  });
}
