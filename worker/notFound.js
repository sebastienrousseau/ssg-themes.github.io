// SPDX-License-Identifier: Apache-2.0 OR MIT
// Runs only for the gallery's own 404 pages (assets.run_worker_first in
// wrangler.jsonc). Static assets would serve them with a 200 status, which
// search engines report as a soft 404. Every other path skips this file.
export default {
  async fetch(request, env) {
    const french = new URL(request.url).pathname.startsWith("/fr/");
    const page = await env.ASSETS.fetch(new URL(french ? "/fr/404/" : "/404/", request.url));
    return new Response(page.body, { status: 404, headers: page.headers });
  },
};
