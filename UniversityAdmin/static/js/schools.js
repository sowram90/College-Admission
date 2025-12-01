// Schools Management JavaScript

function showAddSchoolForm() {
    const modal = document.getElementById('schoolModal');
    modal.classList.remove('hidden');
    modal.style.display = 'block';
}

function closeAddSchoolForm() {
    const modal = document.getElementById('schoolModal');
    modal.classList.add('hidden');
    modal.style.display = 'none';
}

document.getElementById('schoolForm')?.addEventListener('submit', function(e) {
    e.preventDefault();
    
    const schoolData = {
        name: document.getElementById('schoolName').value,
        type: document.getElementById('schoolType').value,
        address: document.getElementById('schoolAddress').value,
        description: document.getElementById('schoolDescription').value
    };
    
    console.log('School data:', schoolData);
    showNotification('School added successfully!');
    closeAddSchoolForm();
    this.reset();
});

// Search functionality
document.getElementById('searchInput')?.addEventListener('input', function(e) {
    const searchTerm = e.target.value.toLowerCase();
    const schoolCards = document.querySelectorAll('.school-card');
    
    schoolCards.forEach(card => {
        const schoolName = card.querySelector('h3').textContent.toLowerCase();
        if (schoolName.includes(searchTerm)) {
            card.style.display = 'block';
        } else {
            card.style.display = 'none';
        }
    });
});

// Filter by type
document.getElementById('typeFilter')?.addEventListener('change', function(e) {
    const filterType = e.target.value.toLowerCase();
    const schoolCards = document.querySelectorAll('.school-card');
    
    schoolCards.forEach(card => {
        if (!filterType) {
            card.style.display = 'block';
        } else {
            const schoolType = card.querySelector('.school-type').textContent.toLowerCase();
            if (schoolType.includes(filterType)) {
                card.style.display = 'block';
            } else {
                card.style.display = 'none';
            }
        }
    });
});
