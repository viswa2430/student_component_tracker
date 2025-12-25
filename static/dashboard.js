document.addEventListener("DOMContentLoaded", function () {
    console.log("🚀 Project Tracker Dashboard Initialized");

    // 1. Auto-dismiss Flash Messages after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 500);
        }, 5000);
    });

    // 2. Real-time Table Search/Filter
    const searchInput = document.getElementById('dashboardSearch');
    if (searchInput) {
        searchInput.addEventListener('keyup', function () {
            const filter = searchInput.value.toLowerCase();
            const rows = document.querySelectorAll('table tbody tr');

            rows.forEach(row => {
                const text = row.innerText.toLowerCase();
                row.style.display = text.includes(filter) ? '' : 'none';
            });
        });
    }

    // 3. Simple Table Sorter (visual cue)
    const headers = document.querySelectorAll('th');
    headers.forEach(header => {
        header.style.cursor = 'pointer';
        header.addEventListener('click', () => {
            console.log(`Sorting by: ${header.innerText}`);
            // Logic for actual sorting can be added here
        });
    });
});