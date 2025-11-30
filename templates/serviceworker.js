// Um Service Worker básico para permitir a instalação
self.addEventListener('install', function(event) {
    console.log('Service Worker instalado com sucesso.');
});

self.addEventListener('fetch', function(event) {
    // Simplesmente processa os pedidos normalmente (sem cache complexo por enquanto)
    event.respondWith(fetch(event.request));
});