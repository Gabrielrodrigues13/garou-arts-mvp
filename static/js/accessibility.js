const button = document.getElementById('contraste');
button.addEventListener('click', () => {
  const active = document.body.classList.toggle('contrast');
  button.setAttribute('aria-pressed', String(active));
});