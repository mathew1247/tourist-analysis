/**
 * login.js
 * Handles form authentication only.
 * On success: stores token + user in localStorage, then navigates to loading.html.
 * The loading page reads the stored role and redirects to the correct dashboard.
 */
document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('loginForm');
    const togglePasswordBtn = document.getElementById('togglePassword');
    const passwordInput = document.getElementById('password');
    const loginBtn = document.getElementById('loginBtn');

    // ── Toggle password visibility ───────────────────────────────────────
    togglePasswordBtn.addEventListener('click', () => {
        const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
        passwordInput.setAttribute('type', type);
        const icon = togglePasswordBtn.querySelector('i');
        icon.setAttribute('data-lucide', type === 'text' ? 'eye-off' : 'eye');
        lucide.createIcons();
    });

    // ── Login form submit ────────────────────────────────────────────────
    loginForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        loginBtn.disabled = true;
        loginBtn.innerHTML = '<svg class="animate-spin -ml-1 mr-2 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg> Signing In...';

        const email = document.getElementById('email').value.trim();
        const password = document.getElementById('password').value;

        try {
            const res = await fetch('http://localhost:5001/api/login', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email, password })
            });

            const data = await res.json();

            if (!res.ok) {
                alert(data.error || 'Login failed. Check your credentials.');
                loginBtn.disabled = false;
                loginBtn.innerHTML = 'Sign In';
                return;
            }

            // ── Store session ──────────────────────────────────────────
            localStorage.setItem('token', data.token);
            localStorage.setItem('user', JSON.stringify(data.user));
            localStorage.setItem('role', data.user.role || 'tourist');

            // ── Fade out then go to loading.html ──────────────────────
            document.body.style.transition = 'opacity 0.4s ease';
            document.body.style.opacity = '0';
            setTimeout(() => {
                // Single loading page for all users — role is read from localStorage there
                window.location.href = 'admin/loading.html';
            }, 400);

        } catch (err) {
            alert('Cannot connect to backend. Make sure the server is running on port 5001.');
            loginBtn.disabled = false;
            loginBtn.innerHTML = 'Sign In';
        }
    });
});
