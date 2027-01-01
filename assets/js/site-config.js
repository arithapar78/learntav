/* ========================================
   LearnTAV site configuration — single source of truth.

   The certificate price is also written in the pages (PRICE in
   scripts/build/pages_course.py, and the terms and contact pages). Run
       node scripts/check-site.mjs
   after editing to confirm every page still agrees with this file.
   ======================================== */
(function () {
    'use strict';

    var CONFIG = {
        contact: {
            email: 'hello@learntav.com'
        },

        course: {
            slug: 'vibe-coding-101',
            name: 'Vibe Coding 101',
            price: 0,
            // One-time price of the optional certificate, in dollars.
            certificatePrice: 1.99,
            // Certificate payment is a placeholder. Flip only when a verified
            // checkout exists and the terms and privacy pages say so.
            paymentEnabled: false,
            // Supabase project that keeps the anonymous course counts. The key is
            // the publishable one, safe to show: it can only add 1 to a count.
            // Leave both empty to turn counting off.
            counter: { url: 'https://tuadrdnikhtpwsozrqov.supabase.co', key: 'sb_publishable_ZF6MQWNrQH08wDXWAUrmpw_mn2rgko5' }
        }
    };

    window.LearnTAVConfig = CONFIG;
})();
