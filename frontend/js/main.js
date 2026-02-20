// Newsletter subscription form
document.querySelector('.newsletter form').addEventListener('submit', async (e) => {
  e.preventDefault();
  const email = e.target.querySelector('input').value;

  try {
    const response = await fetch('http://127.0.0.1:8000/subscribe', {
      method: 'POST',
      body: new URLSearchParams({ email }),
    });
    const data = await response.json();
    alert(data.message);
  } catch (err) {
    alert('Error connecting to server!');
  }
});

// Add to cart buttons
document.querySelectorAll('.featured-products button').forEach(button => {
  button.addEventListener('click', async () => {
    const product = button.parentElement.querySelector('h3').innerText;

    try {
      const response = await fetch('http://127.0.0.1:8000/add-to-cart', {
        method: 'POST',
        body: new URLSearchParams({ product }),
      });
      const data = await response.json();
      alert(data.message);
    } catch (err) {
      alert('Server error, please try again later.');
    }
  });
});
