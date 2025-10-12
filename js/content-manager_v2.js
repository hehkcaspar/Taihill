/**
 * Taihill Venture - Content Manager
 * Dynamically loads and renders portfolio, team, and about content from JSON files
 */

document.addEventListener('DOMContentLoaded', () => {
    loadAboutContent();
    loadPortfolioItems();
    loadTeamItems();
});

/**
 * Fetch and display About Us content
 */
async function loadAboutContent() {
    try {
        const response = await fetch('json/about.json');
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        
        const data = await response.json();
        updateElement('about-title', data.title, 'textContent');
        // Convert \n to <br> for line breaks, similar to portfolio and team descriptions
        const descriptionWithBreaks = data.description.replace(/\n/g, '<br>');
        updateElement('about-description', descriptionWithBreaks, 'innerHTML');
    } catch (error) {
        console.error('Error loading about content:', error);
    }
}

/**
 * Fetch and display portfolio items
 */
async function loadPortfolioItems() {
    try {
        const response = await fetch('json/portfolio.json');
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        
        const data = await response.json();
        renderItems('#portfolio-items', data, createPortfolioCard);
    } catch (error) {
        console.error('Error loading portfolio items:', error);
    }
}

/**
 * Fetch and display team members
 */
async function loadTeamItems() {
    try {
        const response = await fetch('json/team.json');
        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        
        const data = await response.json();
        renderItems('#team-items', data, createTeamCard);
    } catch (error) {
        console.error('Error loading team items:', error);
    }
}

/**
 * Update element content safely
 * @param {string} elementId - The ID of the element to update
 * @param {string} content - The content to set
 * @param {string} property - The property to update ('textContent' or 'innerHTML')
 */
function updateElement(elementId, content, property = 'textContent') {
    const element = document.getElementById(elementId);
    if (element && content) {
        element[property] = content;
    }
}

/**
 * Render items into a container
 * @param {string} containerSelector - CSS selector for the container
 * @param {Array} items - Array of items to render
 * @param {Function} cardCreator - Function to create card HTML
 */
function renderItems(containerSelector, items, cardCreator) {
    const container = document.querySelector(containerSelector);
    if (!container || !Array.isArray(items)) return;

    container.innerHTML = '';
    const fragment = document.createDocumentFragment();

    // Filter out hidden items (hidden: 1 means do not display)
    const visibleItems = items.filter(item => {
        // If 'hidden' key doesn't exist or is 0 (number or string), display the item
        return !item.hidden || item.hidden === 0 || item.hidden === "0";
    });

    visibleItems.forEach(item => {
        const div = document.createElement('div');
        div.className = 'col-sm-6 col-md-4';
        div.setAttribute('role', 'listitem');
        div.innerHTML = cardCreator(item);
        fragment.appendChild(div);
    });

    container.appendChild(fragment);
}

/**
 * Create portfolio card HTML
 * @param {Object} item - Portfolio item data
 * @returns {string} HTML string
 */
function createPortfolioCard({ link, image, title, description }) {
    return `
        <article class="project-item">
            <div class="project-image">
                <a href="${escapeHtml(link)}" target="_blank" rel="noopener noreferrer" aria-label="Visit ${escapeHtml(title)} website">
                    <img src="${escapeHtml(image)}" alt="${escapeHtml(title)}" class="img-fluid" loading="lazy">
                    <div class="overlay" aria-hidden="true">
                        <div class="details">
                            <h3>${escapeHtml(title)}</h3>
                            <p>${escapeHtml(description).replace(/\n/g, '<br>')}</p>
                        </div>
                    </div>
                </a>
            </div>
        </article>
    `;
}

/**
 * Create team member card HTML
 * @param {Object} item - Team member data
 * @returns {string} HTML string
 */
function createTeamCard({ link, image, name, title, description }) {
    return `
        <article class="project-item">
            <div class="project-image">
                <a href="${escapeHtml(link)}" target="_blank" rel="noopener noreferrer" aria-label="View ${escapeHtml(name)}'s profile">
                    <img src="${escapeHtml(image)}" alt="${escapeHtml(name)}" class="img-fluid" loading="lazy">
                    <div class="overlay" aria-hidden="true">
                        <div class="details">
                            <h3>${escapeHtml(name)}</h3>
                            <h4>${escapeHtml(title)}</h4>
                            <p>${escapeHtml(description).replace(/\n/g, '<br>')}</p>
                        </div>
                    </div>
                </a>
            </div>
        </article>
    `;
}

/**
 * Escape HTML to prevent XSS attacks
 * @param {string} str - String to escape
 * @returns {string} Escaped string
 */
function escapeHtml(str) {
    if (typeof str !== 'string') return '';
    const div = document.createElement('div');
    div.textContent = str;
    return div.innerHTML;
}