function fetchEvents() {
    fetch('/events')
        .then(response => response.json())
        .then(data => {
            const container = document.getElementById('events-container');

            if (data.length === 0) {
                if (!container.querySelector('.loading')) {
                    container.innerHTML = '<div class="loading">No events yet...</div>';
                }
                return;
            }

            container.innerHTML = ''; // Clear current to rebuild (simple approach for strict ordering)
            // In a more complex app, we'd diff and append, but for 20 items simply replacing is fine and ensures no duplication bugs easily.

            data.forEach(event => {
                const card = document.createElement('div');
                card.className = 'event-card';

                let icon = '📝';
                let message = '';

                // Format event message
                // PUSH: {author} pushed to {to_branch} on {timestamp}
                // PR: {author} submitted a pull request from {from_branch} to {to_branch} on {timestamp}
                // MERGE: {author} merged branch {from_branch} to {to_branch} on {timestamp}

                // Note: The prompt asks for "on {timestamp}" at the end of the sentence.
                // However, I also display timestamp separately potentially, but let's follow the Rules strictly for the main text.

                const author = `<span class="highlight">${event.author}</span>`;
                const toBranch = `< code>${event.to_branch}</code>`;
                const fromBranch = event.from_branch ? `<code>${event.from_branch}</code>` : '';
                const timestamp = event.timestamp;

                if (event.action === 'PUSH') {
                    icon = '🚀';
                    message = `${author} pushed to ${toBranch} on ${timestamp}`;
                } else if (event.action === 'PULL_REQUEST') {
                    icon = '🔀';
                    message = `${author} submitted a pull request from ${fromBranch} to ${toBranch} on ${timestamp}`;
                } else if (event.action === 'MERGE') {
                    icon = '💜';
                    message = `${author} merged branch ${fromBranch} to ${toBranch} on ${timestamp}`;
                }

                card.innerHTML = `
                    <div class="event-icon">${icon}</div>
                    <div class="event-content">
                        <div class="event-text">${message}</div>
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
