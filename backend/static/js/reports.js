document.addEventListener('DOMContentLoaded', () => {
    AOS.init({ duration: 600, once: true });
    renderSidebar('reports');
    renderNavbar('Reports');
    renderFooter();
    lucide.createIcons();

    // PDF Download Mock Logic
    const downloadBtn = document.getElementById('downloadPdfBtn');
    
    downloadBtn.addEventListener('click', () => {
        // Change button state
        const originalText = downloadBtn.innerHTML;
        downloadBtn.innerHTML = `<i data-lucide="loader-2" class="w-4 h-4 animate-spin"></i> Generating PDF...`;
        downloadBtn.disabled = true;
        lucide.createIcons();

        // Simulate download delay
        setTimeout(() => {
            // Restore button
            downloadBtn.innerHTML = originalText;
            downloadBtn.disabled = false;
            lucide.createIcons();
            
            // Show a simple alert (in real app, this would trigger actual download)
            alert("Tourism_Analytics_Report.pdf has been downloaded successfully.");
        }, 1500);
    });

    // Make report cards clickable for interaction
    const cards = document.querySelectorAll('.hover-card');
    cards.forEach(card => {
        card.addEventListener('click', () => {
            // Remove primary border from all
            cards.forEach(c => {
                c.classList.remove('border-primary');
                c.classList.add('border-gray-200');
            });
            // Add to clicked
            card.classList.remove('border-gray-200');
            card.classList.add('border-primary');
            
            // Re-render table data here in a real app
        });
    });
});
