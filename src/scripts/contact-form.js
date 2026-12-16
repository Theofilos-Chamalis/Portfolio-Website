// Sends the contact form without leaving the page. Without JavaScript the form still posts normally.
{
  const form = document.getElementById('contact-form');
  const status = document.getElementById('contact-status');
  const button = form.querySelector('button');

  const send = async () => {
    const response = await fetch(form.action, {
      method: 'POST',
      body: new URLSearchParams(new FormData(form)),
    });
    const reply = new DOMParser().parseFromString(await response.text(), 'text/html');
    const message = reply.querySelector('.success p, .error_message p');
    if (!response.ok || !message) throw new Error('Unexpected reply from the contact form');
    if (message.closest('.success')) form.reset();
    return message.textContent;
  };

  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    button.disabled = true;
    status.textContent = 'Sending…';
    try {
      status.textContent = await send();
    } catch {
      status.textContent = 'That did not go through. Please email theofxam@gmail.com instead.';
    }
    button.disabled = false;
  });
}
