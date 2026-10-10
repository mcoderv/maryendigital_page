const translations = {
    es: {
        title: "En construcción",
        description: "Estamos preparando algo increíble. Vuelve pronto."
    },
    en: {
        title: "Under construction",
        description: "We are preparing something amazing. Come back soon."
    }
};

const btnEs = document.getElementById('btn-es');
const btnEn = document.getElementById('btn-en');
const title = document.getElementById('title');
const description = document.getElementById('description');

btnEs.addEventListener('click', () => {
    title.textContent = translations.es.title;
    description.textContent = translations.es.description;
    btnEs.classList.add('active');
    btnEn.classList.remove('active');
    document.documentElement.lang = 'es';
});

btnEn.addEventListener('click', () => {
    title.textContent = translations.en.title;
    description.textContent = translations.en.description;
    btnEn.classList.add('active');
    btnEs.classList.remove('active');
    document.documentElement.lang = 'en';
});