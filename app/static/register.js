document.querySelector('#register').addEventListener('submit', async (event) => {
    event.preventDefault();

    const data = Object.fromEntries(new FormData(event.target).entries());
    const result = document.querySelector('#result');

    try {
        const response = await fetch('/api/auth/register', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            credentials: 'omit',
            body: JSON.stringify(data)
        });

        result.textContent = response.ok
            ? 'Registration successful'
            : 'Registration failed';
    } catch {
        result.textContent = 'Registration failed. Please try again.';
    }
});
