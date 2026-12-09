// L'URL pubblico non contiene credenziali. Il browser riconosce Codespaces.
const host = window.location.hostname;
export const environment = {
  apiUrl: host.endsWith('-4200.app.github.dev')
    ? `https://${host.replace(/-4200\.app\.github\.dev$/, '-5000.app.github.dev')}/api`
    : 'http://localhost:5000/api',
};
