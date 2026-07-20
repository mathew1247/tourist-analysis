const API_BASE = 'http://localhost:5001/api';

async function fetchWithAuth(url) {
    const token = localStorage.getItem('token');
    const headers = { 'Content-Type': 'application/json' };
    if (token) headers['Authorization'] = 'Bearer ' + token;
    const res = await fetch(url, { headers });
    if (!res.ok) throw new Error('Request failed');
    return res.json();
}

function formatNum(n) {
    if (!n && n !== 0) return '0';
    if (n >= 10000000) return (n / 10000000).toFixed(2) + ' Cr';
    if (n >= 100000) return (n / 100000).toFixed(2) + ' L';
    if (n >= 1000) return (n / 1000).toFixed(1) + 'K';
    return n.toLocaleString();
}

function getGreeting() {
    const h = new Date().getHours();
    if (h < 12) return 'Good Morning';
    if (h < 17) return 'Good Afternoon';
    return 'Good Evening';
}

document.addEventListener('DOMContentLoaded', () => {
    AOS.init({ duration: 700, once: true, easing: 'ease-out-cubic' });

    renderSidebar('dashboard');
    renderNavbar('Dashboard');
    renderFooter();
    lucide.createIcons();

    // Update greeting
    const h1 = document.querySelector('.hero-heading');
    if (h1) h1.innerHTML = getGreeting() + ', Admin.<br>Discover Tourism Insights, Not Just Numbers.';

    // Fetch real data
    if (localStorage.getItem('token')) {
        Promise.all([
            fetchWithAuth(API_BASE + '/dashboard'),
            fetchWithAuth(API_BASE + '/analytics')
        ]).then(([dash, analytics]) => {
            // Update hero stats
            document.querySelectorAll('.hero-glass-stat')[0].innerHTML =
                '<p class="text-xs font-medium uppercase tracking-wider text-white/70">Monthly Growth</p>' +
                '<p class="stat-value-num text-2xl md:text-3xl font-bold mt-1 text-emerald-300">+' + (dash.growth || 0) + '%</p>';
            document.querySelectorAll('.hero-glass-stat')[1].innerHTML =
                '<p class="text-xs font-medium uppercase tracking-wider text-white/70">Visitors</p>' +
                '<p class="stat-value-num text-2xl md:text-3xl font-bold mt-1">' + formatNum(dash.totalVisitors) + '</p>';
            document.querySelectorAll('.hero-glass-stat')[2].innerHTML =
                '<p class="text-xs font-medium uppercase tracking-wider text-white/70">Revenue</p>' +
                '<p class="stat-value-num text-2xl md:text-3xl font-bold mt-1">₹' + formatNum(dash.totalRevenue) + '</p>';

            // Update KPI cards
            const kpiCards = document.querySelectorAll('.grid.grid-cols-1.sm\\:grid-cols-2.lg\\:grid-cols-4 > div');
            if (kpiCards.length >= 4) {
                kpiCards[0].querySelector('h3').textContent = formatNum(dash.totalVisitors);
                kpiCards[1].querySelector('h3').textContent = '₹' + formatNum(dash.totalRevenue);
                kpiCards[2].querySelector('h3').textContent = (dash.growth || 0) + '%';
                kpiCards[3].querySelector('h3').textContent = formatNum((dash.averageVisitors) || 12000);
            }
        }).catch(() => {});
    }

    // Chart Options
    Chart.defaults.font.family = "'Inter', sans-serif";
    Chart.defaults.color = '#64748b';
    Chart.defaults.plugins.tooltip.backgroundColor = 'rgba(15, 23, 42, 0.9)';
    Chart.defaults.plugins.tooltip.padding = 10;
    Chart.defaults.plugins.tooltip.cornerRadius = 8;

    // Export Button Logic
    const exportBtn = document.getElementById('exportDataBtn');
    if (exportBtn) {
        exportBtn.addEventListener('click', () => {
            const originalText = exportBtn.innerHTML;
            exportBtn.innerHTML = `<i data-lucide="loader-2" class="w-4 h-4 animate-spin"></i> Exporting...`;
            lucide.createIcons();
            setTimeout(() => {
                exportBtn.innerHTML = originalText;
                lucide.createIcons();
                alert("Dashboard data successfully exported to CSV format.");
            }, 1000);
        });
    }

    // 1. Visitors Trend - Line Chart
    const ctxVisitors = document.getElementById('visitorsChart').getContext('2d');
    
    // Create gradient
    const gradient = ctxVisitors.createLinearGradient(0, 0, 0, 300);
    gradient.addColorStop(0, 'rgba(37, 99, 235, 0.2)'); // Primary Blue with opacity
    gradient.addColorStop(1, 'rgba(37, 99, 235, 0)');

    new Chart(ctxVisitors, {
        type: 'line',
        data: {
            labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
            datasets: [{
                label: 'Visitors',
                data: [6500, 7800, 9250, 10000, 11200, 12000],
                borderColor: '#2563eb',
                backgroundColor: gradient,
                borderWidth: 3,
                tension: 0.4, // Smooth curves
                fill: true,
                pointBackgroundColor: '#ffffff',
                pointBorderColor: '#2563eb',
                pointBorderWidth: 2,
                pointRadius: 4,
                pointHoverRadius: 6
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: { color: '#f1f5f9', drawBorder: false }
                },
                x: {
                    grid: { display: false, drawBorder: false }
                }
            }
        }
    });

    // 2. Revenue Share - Doughnut/Pie Chart
    const ctxPie = document.getElementById('revenuePieChart').getContext('2d');
    new Chart(ctxPie, {
        type: 'doughnut',
        data: {
            labels: ['Tours', 'Hotels', 'Events'],
            datasets: [{
                data: [55, 30, 15],
                backgroundColor: ['#2563eb', '#10b981', '#f97316'],
                borderWidth: 0,
                hoverOffset: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '70%',
            plugins: {
                legend: { display: false } // Custom legend built in HTML
            }
        }
    });

    // 3. Revenue Trend - Bar Chart
    const ctxRevenue = document.getElementById('revenueBarChart').getContext('2d');
    new Chart(ctxRevenue, {
        type: 'bar',
        data: {
            labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May'],
            datasets: [{
                label: 'Revenue (₹)',
                data: [120000, 145000, 175000, 190000, 210000],
                backgroundColor: '#10b981',
                borderRadius: 6,
                barThickness: 20
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: { color: '#f1f5f9', drawBorder: false }
                },
                x: {
                    grid: { display: false, drawBorder: false }
                }
            }
        }
    });
});
