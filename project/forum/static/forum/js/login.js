document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('login-form');
    if (!loginForm) return;

    loginForm.addEventListener('submit', async (event) => {
        event.preventDefault();

        const messageEl = document.getElementById('login-message');
        const payload = {
            username: document.getElementById('username').value,
            password: document.getElementById('password').value,
        };

        const response = await fetch('/login/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken'),
            },
            body: JSON.stringify(payload),
        });

        const data = await response.json();
        if (response.ok && data.success) {
            messageEl.textContent = `Welcome back, ${data.username}!`;
            await loadUserStatus();
            return;
        }

        messageEl.textContent = data.error || 'Sign in failed.';
    });
});
