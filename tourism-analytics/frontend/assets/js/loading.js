/**
 * loading.js
 * Called by admin/loading.html once the animation has fully completed.
 *
 * Responsibilities:
 *  1. Guard: if no session exists, send back to login.
 *  2. Read the stored role from localStorage.
 *  3. Redirect to the correct dashboard — admin or tourist.
 *
 * The loading.html inline animation script calls window.redirectAfterLoad()
 * when rawProgress reaches 1. A fallback timeout is also set equal to the
 * animation duration + 1 s in case the rAF callback is never triggered.
 */

(function () {
    'use strict';

    // ── Animation total duration (must match totalDuration in loading.html) ──
    const ANIMATION_DURATION_MS = 4500; // 4.5 s — adjust if loading.html changes
    const FALLBACK_DELAY_MS = ANIMATION_DURATION_MS + 1000;

    // ── Guard: redirect to login if no session ───────────────────────────────
    const token = localStorage.getItem('token');
    if (!token) {
        window.location.href = '../login.html';
    }

    // ── Role-based destination ───────────────────────────────────────────────
    function getDestination() {
        const role = localStorage.getItem('role') || 'tourist';
        if (role === 'Super Administrator' || role === 'Admin') {
            return 'dashboard.html'; // relative to admin/ folder
        }
        return '../tourist/home.html';
    }

    // ── Redirect (called once animation finishes) ────────────────────────────
    window.redirectAfterLoad = function () {
        // Prevent double-fires
        if (window._redirectFired) return;
        window._redirectFired = true;

        document.body.classList.add('fade-out');
        setTimeout(() => {
            window.location.href = getDestination();
        }, 500);
    };

    // ── Fallback timeout (animation duration + buffer) ───────────────────────
    // Fires only if the animation's rAF loop never calls redirectAfterLoad().
    setTimeout(() => {
        window.redirectAfterLoad();
    }, FALLBACK_DELAY_MS);

})();
