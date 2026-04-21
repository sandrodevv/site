document.addEventListener('DOMContentLoaded', () => {
    const registerForm = document.getElementById('register-form');
    if (!registerForm) return;

    registerForm.addEventListener('submit', async (event) => {
        event.preventDefault();

        const messageEl = document.getElementById('register-message');
        const payload = {
            username: document.getElementById('username').value,
            email: document.getElementById('email').value,
            password1: document.getElementById('password1').value,
            password2: document.getElementById('password2').value,
        };

        const response = await fetch('/test-user/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken'),
            },
            body: JSON.stringify(payload),
        });

        const data = await response.json();
        if (response.ok && data.success) {
            messageEl.textContent = 'Account created successfully. You can sign in now.';
            event.target.reset();
            return;
        }

        if (data.errors) {
            const firstKey = Object.keys(data.errors)[0];
            messageEl.textContent = data.errors[firstKey][0];
            return;
        }

        messageEl.textContent = data.error || 'Registration failed.';
    });
});
