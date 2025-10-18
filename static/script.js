// Just a soft fade-in animation for the hero section
document.addEventListener('DOMContentLoaded', () => {
    document.querySelector('.content').style.opacity = 0;
    setTimeout(() => {
        document.querySelector('.content').style.transition = 'opacity 1.5s ease';
        document.querySelector('.content').style.opacity = 1;
    }, 300);
});
