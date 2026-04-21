function getCookie(name) {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) return parts.pop().split(';').shift();
    return '';
}

function loadUserStatus() {
    fetch('/api/me/')
        .then(async (res) => {
            const data = await res.json();
            return { ok: res.ok, data };
        })
        .then(data => {
            const el = document.getElementById('user-status');
            if (!el) return;
            if (data.ok && data.data.username) {
                el.innerHTML = `
                    <p>Logged in as: <strong>${data.data.username}</strong></p>
                    <button id="logout-btn" type="button">Logout</button>`;

                const logoutBtn = document.getElementById('logout-btn');
                if (!logoutBtn) return;
                logoutBtn.addEventListener('click', async () => {
                    const res = await fetch('/logout/', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                            'X-CSRFToken': getCookie('csrftoken'),
                        },
                        body: JSON.stringify({}),
                    });

                    if (res.ok) {
                        await loadUserStatus();
                    }
                });
            } else {
                el.innerHTML = `<a href="/login/">Sign In</a>`;
            }
        })
        .catch(() => {
            const el = document.getElementById('user-status');
            if (!el) return;
            el.innerHTML = `<a href="/login/">Sign In</a>`;
        });
}

document.addEventListener('DOMContentLoaded', loadUserStatus);
