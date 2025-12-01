// Accounts Management JavaScript

function showAddAccountForm() {
    const modal = document.getElementById('accountModal');
    modal.classList.remove('hidden');
    modal.style.display = 'block';
}

function closeAddAccountForm() {
    const modal = document.getElementById('accountModal');
    modal.classList.add('hidden');
    modal.style.display = 'none';
}

document.getElementById('accountForm')?.addEventListener('submit', function(e) {
    e.preventDefault();
    
    const accountData = {
        username: document.getElementById('username').value,
        email: document.getElementById('email').value,
        telephone: document.getElementById('telephone').value,
        name: document.getElementById('fullName').value,
        password: document.getElementById('password').value
    };
    
    console.log('Account data:', accountData);
    showNotification('Account created successfully!');
    closeAddAccountForm();
    this.reset();
});

// Search functionality
document.getElementById('searchInput')?.addEventListener('input', function(e) {
    const searchTerm = e.target.value.toLowerCase();
    const rows = document.querySelectorAll('#accountsTableBody tr');
    
    rows.forEach(row => {
        const username = row.cells[1].textContent.toLowerCase();
        const name = row.cells[2].textContent.toLowerCase();
        
        if (username.includes(searchTerm) || name.includes(searchTerm)) {
            row.style.display = 'table-row';
        } else {
            row.style.display = 'none';
        }
    });
});

// Filter by status
document.getElementById('statusFilter')?.addEventListener('change', function(e) {
    const filterStatus = e.target.value.toLowerCase();
    const rows = document.querySelectorAll('#accountsTableBody tr');
    
    rows.forEach(row => {
        if (!filterStatus) {
            row.style.display = 'table-row';
        } else {
            const status = row.cells[4].textContent.toLowerCase();
            if (status.includes(filterStatus)) {
                row.style.display = 'table-row';
            } else {
                row.style.display = 'none';
            }
        }
    });
});
