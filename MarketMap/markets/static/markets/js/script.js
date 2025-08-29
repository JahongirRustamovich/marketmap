// markets/static/markets/js/script.js

// Bu fayl ichida hozircha bozorlar ro'yxatidagi modal oynani boshqaruvchi JS bor

document.addEventListener('DOMContentLoaded', () => {
  const marketLinks = document.querySelectorAll('.market-link');
  const modal = document.getElementById('registerModal');
  const buyerBtn = document.getElementById('buyerBtn');
  const ownerBtn = document.getElementById('ownerBtn');
  const closeModalBtn = document.getElementById('closeModal');

  marketLinks.forEach(link => {
    link.addEventListener('click', (e) => {
      e.preventDefault();
      modal.style.display = 'block';
    });
  });

  buyerBtn.addEventListener('click', () => {
    window.location.href = '/register/buyer/';
  });

  ownerBtn.addEventListener('click', () => {
    window.location.href = '/register/owner/';
  });

  closeModalBtn.addEventListener('click', () => {
    modal.style.display = 'none';
  });

  // Modal oynani ESC tugmasi bilan yopish uchun
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && modal.style.display === 'block') {
      modal.style.display = 'none';
    }
  });
});






