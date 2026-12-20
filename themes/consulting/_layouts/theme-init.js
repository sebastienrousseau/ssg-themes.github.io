/*!
 * SPDX-License-Identifier: MIT
 */
(function () {
  "use strict";
  document.documentElement.classList.remove("no-js");
  try {
    var saved = localStorage.getItem("theme");
    if (saved === "light" || saved === "dark") {
      document.documentElement.setAttribute("data-theme", saved);
    }
  } catch (e) {
    /* localStorage unavailable: keep OS preference */
  }
})();
