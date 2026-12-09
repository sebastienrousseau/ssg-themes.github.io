// SPDX-License-Identifier: Apache-2.0 OR MIT
// Retires a service worker that an earlier build of the site registered at
// /service-worker.js. A returning visitor's browser fetches this file on
// its next update check; it then deletes every cache the old worker
// kept, unregisters itself and reloads open pages, so they show the
// current site instead of the cached copy. The current site registers no
// service worker.
self.addEventListener("install", () => self.skipWaiting());

self.addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      const keys = await caches.keys();
      await Promise.all(keys.map((key) => caches.delete(key)));
      await self.registration.unregister();
      const pages = await self.clients.matchAll({ type: "window" });
      pages.forEach((page) => page.navigate(page.url));
    })(),
  );
});
