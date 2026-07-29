document.addEventListener('DOMContentLoaded', () => {
    AOS.init({ duration: 600, once: true });
    renderSidebar('analytics');
    renderNavbar('Analytics');
    renderFooter();
    lucide.createIcons();

    // Chart Options
    Chart.defaults.font.family = "'Inter', sans-serif";
    Chart.defaults.color = '#64748b';
    Chart.defaults.plugins.tooltip.backgroundColor = 'rgba(15, 23, 42, 0.9)';
    Chart.defaults.plugins.tooltip.padding = 10;
    Chart.defaults.plugins.tooltip.cornerRadius = 8;

    // 1. Monthly Visitors (Bar Chart)
    const ctxMonthly = document.getElementById('monthlyVisitorsChart').getContext('2d');
    new Chart(ctxMonthly, {
        type: 'bar',
        data: {
            labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug'],
            datasets: [{
                label: 'Visitors',
                data: [4200, 5100, 6800, 8500, 12500, 11000, 9500, 10200],
                backgroundColor: '#2563eb',
                borderRadius: 4,
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                y: { beginAtZero: true, grid: { color: '#f1f5f9' } },
                x: { grid: { display: false } }
            }
        }
    });

    // 2. Revenue Growth Trend (Line Chart with Area)
    const ctxGrowth = document.getElementById('revenueGrowthChart').getContext('2d');
    const gradient = ctxGrowth.createLinearGradient(0, 0, 0, 300);
    gradient.addColorStop(0, 'rgba(16, 185, 129, 0.2)');
    gradient.addColorStop(1, 'rgba(16, 185, 129, 0)');

    new Chart(ctxGrowth, {
        type: 'line',
        data: {
            labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug'],
            datasets: [{
                label: 'Revenue (₹)',
                data: [85000, 95000, 120000, 160000, 245000, 210000, 180000, 195000],
                borderColor: '#10b981',
                backgroundColor: gradient,
                borderWidth: 2,
                tension: 0.4,
                fill: true,
                pointRadius: 3,
                pointBackgroundColor: '#ffffff',
                pointBorderColor: '#10b981',
                pointBorderWidth: 2,
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: {
                y: { beginAtZero: true, grid: { color: '#f1f5f9' } },
                x: { grid: { display: false } }
            }
        }
    });

    // 3. Yearly Comparison (Multi-Bar Chart)
    const ctxYearly = document.getElementById('yearlyComparisonChart').getContext('2d');
    new Chart(ctxYearly, {
        type: 'bar',
        data: {
            labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
            datasets: [
                {
                    label: '2025 Visitors',
                    data: [3800, 4200, 5100, 6000, 8500, 9200],
                    backgroundColor: '#cbd5e1',
                    borderRadius: 4,
                },
                {
                    label: '2026 Visitors',
                    data: [4200, 5100, 6800, 8500, 12500, 11000],
                    backgroundColor: '#2563eb',
                    borderRadius: 4,
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { position: 'top', align: 'end', labels: { usePointStyle: true, boxWidth: 8 } }
            },
            scales: {
                y: { beginAtZero: true, grid: { color: '#f1f5f9' } },
                x: { grid: { display: false } }
            }
        }
    });

    // 4. Top Months (Doughnut Chart)
    const ctxTop = document.getElementById('topMonthsChart').getContext('2d');
    new Chart(ctxTop, {
        type: 'doughnut',
        data: {
            labels: ['May', 'Jun', 'Aug', 'Others'],
            datasets: [{
                data: [35, 25, 20, 20],
                backgroundColor: ['#2563eb', '#10b981', '#f97316', '#e2e8f0'],
                borderWidth: 0,
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            cutout: '65%',
            plugins: {
                legend: { position: 'right', labels: { usePointStyle: true, boxWidth: 8, padding: 15 } }
            }
        }
    });
});
