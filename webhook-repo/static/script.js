function fetchEvents() {
    fetch('/events')
        .then(response => response.json())
        .then(data => {
            const container = document.getElementById('events-container');

            if (data.length === 0) {
                container.innerHTML = '<div class="loading">Waiting for events...</div>';
                return;
            }

            container.innerHTML = ''; // Clear current to rebuild

            data.forEach(event => {
                const card = document.createElement('div');
                card.className = 'event-card';

                let icon = '📝';
                let message = '';

                const author = `<span class="highlight">${event.author}</span>`;
                const toBranch = `<code>${event.to_branch}</code>`;
                const fromBranch = event.from_branch ? `<code>${event.from_branch}</code>` : '';
                const timestamp = event.timestamp;

                if (event.action === 'PUSH') {
                    icon = '🚀';
                    message = `${author} pushed to ${toBranch}`;
                } else if (event.action === 'PULL_REQUEST') {
                    icon = '🔀';
                    message = `${author} submitted a pull request from ${fromBranch} to ${toBranch}`;
                } else if (event.action === 'MERGE') {
                    icon = '💜';
                    message = `${author} merged branch ${fromBranch} to ${toBranch}`;
                }

                card.innerHTML = `
                    <div class="event-icon">${icon}</div>
                    <div class="event-content">
                        <div class="event-text">${message}</div>
                        <div class="event-time">${timestamp}</div>
                    </div>
                `;
                container.appendChild(card);
            });
        })
        .catch(error => console.error('Error fetching events:', error));
}

// Poll every 15 seconds
setInterval(fetchEvents, 15000);

// Initial fetch
document.addEventListener('DOMContentLoaded', fetchEvents);
