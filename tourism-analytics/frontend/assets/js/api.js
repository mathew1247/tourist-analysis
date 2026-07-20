const API_BASE_URL = "http://127.0.0.1:5001/api";

function getAuthHeaders() {
    const token = localStorage.getItem('auth_token');
    return {
        'Content-Type': 'application/json',
        'Authorization': token ? `Bearer ${token}` : ''
    };
}

async function authFetch(endpoint, options = {}) {
    const url = `${API_BASE_URL}${endpoint}`;
    options.headers = {
        ...getAuthHeaders(),
        ...options.headers
    };

    try {
        const response = await fetch(url, options);
        if (response.status === 401) {
            localStorage.clear();
            if (!window.location.pathname.endsWith('login.html')) {
                window.location.href = 'login.html';
            }
            throw new Error('Unauthorized');
        }
        return response;
    } catch (error) {
        console.error(`API Fetch Error [${endpoint}]:`, error);
        throw error;
    }
}

function checkLoginStatus() {
    const token = localStorage.getItem('auth_token');
    if (!token && !window.location.pathname.endsWith('login.html')) {
        window.location.href = 'login.html';
    }
}

checkLoginStatus();
