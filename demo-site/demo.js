// All behaviour stays in this document; no requests, persistence or analytics.
const signIn = document.querySelector('#demo-sign-in');
if (signIn) {
  signIn.addEventListener('submit', event => {
    event.preventDefault();
    const displayName = document.querySelector('#display-name').value.trim();
    document.querySelector('[role="status"]').textContent = `Demo session ready for ${displayName}.`;
  });
}
const contact = document.querySelector('#demo-contact');
if (contact) {
  contact.addEventListener('submit', event => {
    event.preventDefault();
    contact.reset();
    document.querySelector('[role="status"]').textContent = 'Demo message accepted. Nothing was sent.';
  });
}
