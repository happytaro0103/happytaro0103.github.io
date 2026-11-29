// トレーナーは https://happytaro0103.github.io/blackjack-trainer/ に移転しました。
// 以前ここで登録された Service Worker と保存データを削除し、自分自身の登録を解除します。
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k.startsWith('bj-trainer-cache-')).map((k) => caches.delete(k))))
      .then(() => self.registration.unregister())
  );
});
