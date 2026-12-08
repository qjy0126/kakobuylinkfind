/* kakobuylinkfind — Firebase Analytics / GA4 (G-TKKB0LKZRQ on kakobuywebsite) */
(function () {
  var firebaseConfig = {
    apiKey: "AIzaSyCjVTTHt-nDqR3bPYLQKV45F41tVpTOxBk",
    authDomain: "kakobuywebsite.firebaseapp.com",
    projectId: "kakobuywebsite",
    storageBucket: "kakobuywebsite.firebasestorage.app",
    messagingSenderId: "588401556889",
    appId: "1:588401556889:web:20a0f314c6e1e08461a708",
    measurementId: "G-TKKB0LKZRQ",
  };

  var MEASUREMENT_ID = firebaseConfig.measurementId;

  window.KF = window.KF || {};
  window.KF.analyticsId = MEASUREMENT_ID;
  window.KF.firebaseConfig = firebaseConfig;

  window.dataLayer = window.dataLayer || [];
  function gtag() {
    window.dataLayer.push(arguments);
  }
  window.gtag = window.gtag || gtag;
  gtag("js", new Date());
  gtag("config", MEASUREMENT_ID, {
    send_page_view: true,
    cookie_flags: "SameSite=None;Secure",
  });

  var s = document.createElement("script");
  s.async = true;
  s.src = "https://www.googletagmanager.com/gtag/js?id=" + MEASUREMENT_ID;
  document.head.appendChild(s);

  var mod = document.createElement("script");
  mod.type = "module";
  mod.textContent =
    'import { initializeApp } from "https://www.gstatic.com/firebasejs/11.6.0/firebase-app.js";\n' +
    'import { getAnalytics } from "https://www.gstatic.com/firebasejs/11.6.0/firebase-analytics.js";\n' +
    "const firebaseConfig = " +
    JSON.stringify(firebaseConfig) +
    ";\n" +
    "const app = initializeApp(firebaseConfig);\n" +
    "window.KF.firebaseApp = app;\n" +
    "window.KF.firebaseAnalytics = getAnalytics(app);\n";
  document.head.appendChild(mod);
})();
