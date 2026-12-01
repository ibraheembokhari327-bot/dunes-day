import os

html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0, viewport-fit=cover">
  
  <!-- ==========================================================================
       SEO OPTIMIZATION: DUNESDAY (DUNE PART 3 × AVENGERS DOOMSDAY MERCH STORE)
       ========================================================================== -->
  <title>DUNESDAY — December 18, 2026 | Dune: Part Three × Avengers: Doomsday Commemorative Merch Store</title>
  <meta name="description" content="Dunesday.ca is the official commemorative merchandise store celebrating the historic December 18, 2026 dual box-office release of Dune: Part Three and Marvel Studios' Avengers: Doomsday. Exclusive limited drops of luxury 300 GSM graphic streetwear.">
  <meta name="keywords" content="dunesday, dunesday.ca, dunesday merch, dune part 3, dune messiah, avengers doomsday, december 18 2026, two worlds collide, box office clash, luxury graphic tees, limited drops, movie merchandise, 300 gsm combed cotton, doctor doom throne room, castle doom, arrakis multiverse">
  <meta name="author" content="Shinobi Media, Black Luminosity, Dunesday">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
  <link rel="canonical" href="https://dunesday.ca/">

  <!-- Geo & Regional Targeting (Canada & US North America) -->
  <meta name="geo.region" content="CA;US">
  <meta name="geo.placename" content="North America">
  <meta name="ICBM" content="45.4215, -75.6972">
  <meta name="author" content="Dunesday Atelier">
  <meta name="publisher" content="Black Luminosity">

  <!-- Open Graph / Facebook / Discord -->
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://dunesday.ca/">
  <meta property="og:title" content="DUNESDAY — Two Worlds Collide | Dec 18, 2026 Commemorative Drops">
  <meta property="og:description" content="Official merch store celebrating the simultaneous release of Dune: Part Three and Avengers: Doomsday on December 18, 2026. Limited-edition 300 GSM luxury graphic tees. Free shipping in North America over $50.">
  <meta property="og:image" content="https://dunesday.ca/assets/logo-dunesday.jpg">
  <meta property="og:site_name" content="Dunesday">
  <meta property="og:locale" content="en_CA">
  <meta property="og:locale:alternate" content="en_US">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:url" content="https://dunesday.ca/">
  <meta name="twitter:title" content="DUNESDAY — Two Worlds Collide | Dec 18, 2026">
  <meta name="twitter:description" content="Dune: Part Three meets Avengers: Doomsday. Limited-run commemorative merch drops. Complimentary North American shipping over $50.">
  <meta name="twitter:image" content="https://dunesday.ca/assets/logo-dunesday.jpg">

  <meta name="theme-color" content="#040508">

  <!-- ==========================================================================
       STRUCTURED DATA: JSON-LD for Schema.org (Google Search, AEO, ChatGPT, Perplexity)
       ========================================================================== -->
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "WebSite",
        "@id": "https://dunesday.ca/#website",
        "url": "https://dunesday.ca/",
        "name": "Dunesday",
        "description": "Two Worlds Collide — Official commemorative merchandise store celebrating the simultaneous release of Dune: Part Three and Avengers: Doomsday on December 18, 2026.",
        "publisher": {
          "@id": "https://dunesday.ca/#organization"
        },
        "inLanguage": "en-CA"
      },
      {
        "@type": "Organization",
        "@id": "https://dunesday.ca/#organization",
        "name": "Dunesday Atelier",
        "url": "https://dunesday.ca/",
        "logo": "https://dunesday.ca/assets/logo-dunesday.jpg",
        "description": "Commemorative pop-culture apparel house celebrating the iconic December 18, 2026 box-office convergence of Dune 3 and Avengers Doomsday.",
        "parentOrganization": {
          "@type": "Organization",
          "name": "Black Luminosity"
        },
        "creator": {
          "@type": "Organization",
          "name": "Shinobi Media"
        },
        "areaServed": [
          { "@type": "Country", "name": "Canada" },
          { "@type": "Country", "name": "United States" }
        ]
      },
      {
        "@type": "ClothingStore",
        "@id": "https://dunesday.ca/#store",
        "name": "Dunesday Commemorative Store",
        "url": "https://dunesday.ca/",
        "currenciesAccepted": "CAD, USD",
        "paymentAccepted": "Shopify Pay, Credit Card, Apple Pay, Google Pay",
        "priceRange": "$$$",
        "parentOrganization": {
          "@id": "https://dunesday.ca/#organization"
        },
        "hasOfferCatalog": {
          "@type": "OfferCatalog",
          "name": "Dunesday December 18, 2026 Limited Drops",
          "itemListElement": [
            {
              "@type": "Product",
              "@id": "https://dunesday.ca/#product-p1",
              "name": "The Dual Clash Four-Panel Heavyweight Tee",
              "image": "https://dunesday.ca/assets/poster-four-panel.png",
              "description": "Four-panel cinematic panoramic composition celebrating Dune: Part Three and Avengers: Doomsday colliding on December 18, 2026. 300 GSM luxury combed cotton with screenprinted archival pigments.",
              "brand": { "@type": "Brand", "name": "Dunesday" },
              "offers": [
                {
                  "@type": "Offer",
                  "priceCurrency": "CAD",
                  "price": "42.00",
                  "priceValidUntil": "2027-12-31",
                  "url": "https://dunesday.ca/#drops",
                  "availability": "https://schema.org/InStock",
                  "itemCondition": "https://schema.org/NewCondition",
                  "areaServed": "CA"
                },
                {
                  "@type": "Offer",
                  "priceCurrency": "USD",
                  "price": "31.00",
                  "priceValidUntil": "2027-12-31",
                  "url": "https://dunesday.ca/#drops",
                  "availability": "https://schema.org/InStock",
                  "itemCondition": "https://schema.org/NewCondition",
                  "areaServed": "US"
                }
              ]
            },
            {
              "@type": "Product",
              "@id": "https://dunesday.ca/#product-p2",
              "name": "Heroes Across the Sands Collector Tee",
              "image": "https://dunesday.ca/assets/heroes-across-sands.png",
              "description": "Paul Atreides and Doctor Doom facing off across the Arrakis spice dunes under a fractured multiversal aurora. 300 GSM heavyweight French Terry blend.",
              "brand": { "@type": "Brand", "name": "Dunesday" },
              "offers": [
                {
                  "@type": "Offer",
                  "priceCurrency": "CAD",
                  "price": "46.00",
                  "priceValidUntil": "2027-12-31",
                  "url": "https://dunesday.ca/#drops",
                  "availability": "https://schema.org/InStock",
                  "itemCondition": "https://schema.org/NewCondition",
                  "areaServed": "CA"
                },
                {
                  "@type": "Offer",
                  "priceCurrency": "USD",
                  "price": "34.00",
                  "priceValidUntil": "2027-12-31",
                  "url": "https://dunesday.ca/#drops",
                  "availability": "https://schema.org/InStock",
                  "itemCondition": "https://schema.org/NewCondition",
                  "areaServed": "US"
                }
              ]
            },
            {
              "@type": "Product",
              "@id": "https://dunesday.ca/#product-p3",
              "name": "Dunesday Commemorative Duo Graphic Tee",
              "image": "https://dunesday.ca/assets/duneday-2.png",
              "description": "The official Dunesday December 18 2026 typography emblem over Arrakis spice storm and Doom's Latverian energy grid. 300 GSM luxury combed cotton.",
              "brand": { "@type": "Brand", "name": "Dunesday" },
              "offers": [
                {
                  "@type": "Offer",
                  "priceCurrency": "CAD",
                  "price": "42.00",
                  "priceValidUntil": "2027-12-31",
                  "url": "https://dunesday.ca/#drops",
                  "availability": "https://schema.org/InStock",
                  "itemCondition": "https://schema.org/NewCondition",
                  "areaServed": "CA"
                },
                {
                  "@type": "Offer",
                  "priceCurrency": "USD",
                  "price": "31.00",
                  "priceValidUntil": "2027-12-31",
                  "url": "https://dunesday.ca/#drops",
                  "availability": "https://schema.org/InStock",
                  "itemCondition": "https://schema.org/NewCondition",
                  "areaServed": "US"
                }
              ]
            },
            {
              "@type": "Product",
              "@id": "https://dunesday.ca/#product-p4",
              "name": "Avengers × Dune Incursion Oversized Tee",
              "image": "https://dunesday.ca/assets/avengers-x-dune.png",
              "description": "Doctor Doom standing atop the broken dunes with Shai-Hulud rising through multiversal lightning. 300 GSM heavyweight luxury drop-shoulder cut.",
              "brand": { "@type": "Brand", "name": "Dunesday" },
              "offers": [
                {
                  "@type": "Offer",
                  "priceCurrency": "CAD",
                  "price": "48.00",
                  "priceValidUntil": "2027-12-31",
                  "url": "https://dunesday.ca/#drops",
                  "availability": "https://schema.org/InStock",
                  "itemCondition": "https://schema.org/NewCondition",
                  "areaServed": "CA"
                },
                {
                  "@type": "Offer",
                  "priceCurrency": "USD",
                  "price": "36.00",
                  "priceValidUntil": "2027-12-31",
                  "url": "https://dunesday.ca/#drops",
                  "availability": "https://schema.org/InStock",
                  "itemCondition": "https://schema.org/NewCondition",
                  "areaServed": "US"
                }
              ]
            }
          ]
        }
      }
    ]
  }
  </script>

  <!-- Typography: Cinzel Decorative, Cinzel, Space Mono -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@700;900&family=Cinzel:wght@600;700;800&family=Space+Mono:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">

  <!-- Three.js CDN -->
  <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>

  <style>
    /* ==========================================================================
       DESIGN TOKENS: DUNE PART 3 × AVENGERS DOOMSDAY (DUNESDAY PALETTE)
       ========================================================================== */
    :root {
      /* Inky Obsidian & Deep Castle Doom Carbon */
      --bg-black: #040508;
      --bg-charcoal: #080b11;
      --bg-slate: #0e131d;
      --bg-card: rgba(11, 15, 23, 0.94);

      /* Doctor Doom / Latverian Emerald Luminescence */
      --doom-emerald: #059669;
      --doom-bright: #10b981;
      --doom-deep: #022c22;
      --doom-glow: rgba(16, 185, 129, 0.45);
      --doom-border: rgba(16, 185, 129, 0.35);

      /* Arrakis Desert Spice & Antique Royal Gold */
      --spice-amber: #d97706;
      --spice-gold: #f59e0b;
      --gold-primary: #d4af37;
      --gold-bright: #f5d77f;
      --gold-dim: #927228;
      --gold-glow: rgba(245, 158, 11, 0.35);

      /* Prescience Blue & Multiversal Rift */
      --spice-blue: #00e5ff;
      --spice-blue-glow: rgba(0, 229, 255, 0.4);

      /* Typography & Off-White Silk */
      --cream: #f4efe4;
      --cream-dim: #9b9589;

      /* Gradients */
      --gold-gradient: linear-gradient(135deg, #fceda6 0%, #d4af37 50%, #907020 100%);
      --doom-gradient: linear-gradient(135deg, #6ee7b7 0%, #10b981 50%, #047857 100%);
      --collide-gradient: linear-gradient(135deg, #f5d77f 0%, #10b981 50%, #00e5ff 100%);

      --border-gold: 1px solid rgba(212, 175, 55, 0.35);
      --border-doom: 1px solid rgba(16, 185, 129, 0.4);

      --font-display: 'Cinzel Decorative', serif;
      --font-serif: 'Cinzel', Georgia, serif;
      --font-mono: 'Space Mono', monospace;

      --transition: 0.35s cubic-bezier(0.16, 1, 0.3, 1);
    }

    *, *::before, *::after {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    html {
      scroll-behavior: smooth;
      background: var(--bg-black);
      color: var(--cream);
      font-family: var(--font-serif);
      font-size: 16px;
      -webkit-font-smoothing: antialiased;
      overflow-x: hidden;
    }

    body {
      background: radial-gradient(circle at 50% 0%, #03251e 0%, var(--bg-black) 65%);
      position: relative;
      min-height: 100vh;
      overflow-x: hidden;
    }

    /* Film Grain Simulation */
    .film-grain {
      position: fixed;
      inset: 0;
      width: 100vw;
      height: 100vh;
      pointer-events: none;
      z-index: 9999;
      opacity: 0.038;
      background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noiseFilter'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.8' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noiseFilter)'/%3E%3C/svg%3E");
    }

    /* Custom Scrollbar */
    ::-webkit-scrollbar {
      width: 7px;
    }
    ::-webkit-scrollbar-track {
      background: var(--bg-black);
    }
    ::-webkit-scrollbar-thumb {
      background: #132b24;
      border: 1px solid var(--doom-emerald);
    }
    ::-webkit-scrollbar-thumb:hover {
      background: var(--doom-emerald);
    }

    /* Container */
    .container {
      width: 100%;
      max-width: 1360px;
      margin: 0 auto;
      padding: 0 1.5rem;
    }

    /* Decorative Frames */
    .deco-frame {
      position: relative;
    }
    .deco-frame::before,
    .deco-frame::after {
      content: '';
      position: absolute;
      width: 8px;
      height: 8px;
      border: 1px solid var(--gold-bright);
      pointer-events: none;
    }
    .deco-frame::before { top: -2px; left: -2px; border-right: none; border-bottom: none; }
    .deco-frame::after { bottom: -2px; right: -2px; border-left: none; border-top: none; }

    .gold-gradient-text {
      background: var(--gold-gradient);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      display: inline-block;
    }

    .doom-gradient-text {
      background: var(--doom-gradient);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      display: inline-block;
    }

    .collide-gradient-text {
      background: var(--collide-gradient);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      display: inline-block;
    }



    /* Product Sticky Banner */
    .product-sticky-banner {
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      z-index: 9998;
      background: rgba(6, 9, 14, 0.95);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--gold-primary);
      box-shadow: 0 4px 25px rgba(0, 0, 0, 0.92), 0 0 15px rgba(212, 175, 55, 0.25);
      padding: 0.42rem 1rem;
      text-align: center;
      transform: translateY(-100%);
      opacity: 0;
      pointer-events: none;
      transition: transform 0.38s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.35s ease;
    }
    .product-sticky-banner.is-visible {
      transform: translateY(0);
      opacity: 1;
      pointer-events: auto;
    }
    .product-sticky-banner .banner-inner {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 0.8rem;
    }
    .product-sticky-banner .banner-diamond {
      color: var(--doom-bright);
      font-size: 0.68rem;
      text-shadow: 0 0 8px var(--doom-glow);
    }
    .product-sticky-banner .banner-text {
      font-family: var(--font-mono);
      font-size: clamp(0.65rem, 1.35vw, 0.78rem);
      letter-spacing: 0.22em;
      text-transform: uppercase;
      color: var(--gold-bright);
      font-weight: 600;
    }

    /* ==========================================================================
       1. HERO SECTION: UNOBSTRUCTED HIGH-FIDELITY 3D DOOMSDAY THRONE ROOM
       ========================================================================== */
    .hero-section {
      position: relative;
      height: 100vh;
      height: 100dvh;
      min-height: 700px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: space-between;
      overflow: hidden;
      padding: 2.2rem 1.25rem 1.8rem;
      touch-action: pan-y;
    }

    #hero-canvas {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      z-index: 1;
    }

    .hero-vignette {
      position: absolute;
      inset: 0;
      z-index: 2;
      pointer-events: none;
      background: radial-gradient(circle at 50% 50%, rgba(4, 5, 8, 0.0) 0%, rgba(4, 5, 8, 0.4) 65%, var(--bg-black) 98%),
                  linear-gradient(180deg, rgba(16, 185, 129, 0.12) 0%, transparent 35%, rgba(4, 5, 8, 0.85) 90%, var(--bg-black) 100%);
    }

    /* Top: Clean Emblem + Tagline Badge */
    .hero-top-bar {
      position: relative;
      z-index: 3;
      text-align: center;
      margin-top: 0.5rem;
    }

    .hero-logo-patch {
      width: 84px;
      max-width: 25vw;
      margin: 0 auto 0.6rem;
      border: 1.5px solid var(--gold-primary);
      box-shadow: 0 0 25px rgba(16, 185, 129, 0.4), 0 0 35px rgba(212, 175, 55, 0.3);
      overflow: hidden;
      background: #000;
      transition: transform var(--transition), box-shadow var(--transition);
      cursor: pointer;
    }
    .hero-logo-patch:hover {
      transform: scale(1.05);
      box-shadow: 0 0 45px var(--doom-bright), 0 0 65px var(--gold-bright);
    }
    .hero-logo-patch img {
      width: 100%;
      height: auto;
      display: block;
    }

    .hero-tagline-box {
      display: inline-flex;
      align-items: center;
      gap: 0.75rem;
      padding: 0.45rem 1.6rem;
      border: 1px solid rgba(212, 175, 55, 0.4);
      background: rgba(8, 11, 17, 0.82);
      box-shadow: 0 0 30px rgba(16, 185, 129, 0.25);
    }
    .hero-tagline {
      font-family: var(--font-mono);
      font-size: clamp(0.72rem, 1.3vw, 0.9rem);
      letter-spacing: 0.32em;
      text-transform: uppercase;
      color: var(--gold-bright);
    }
    .hero-tagline-pill {
      font-family: var(--font-mono);
      font-size: 0.65rem;
      background: var(--doom-deep);
      color: var(--doom-bright);
      border: 1px solid var(--doom-emerald);
      padding: 0.12rem 0.55rem;
      letter-spacing: 0.18em;
    }

    /* Bottom: Sub-line & Scroll CTA (Center is 100% Unobstructed) */
    /* ==========================================================================
       HERO TOP FEATURED PRODUCTS DOCK (+60% Enlarged Viewable Cards)
       ========================================================================== */
    .hero-mini-drops-wrap {
      width: 100%;
      max-width: 1180px;
      margin: 0 auto 0.95rem;
      position: relative;
      z-index: 4;
    }
    .hero-mini-drops {
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 0.9rem;
      flex-wrap: nowrap;
    }
    /* ENFORCE: On Desktop, strictly only the first 4 products are visible (even if 10+ are input) */
    .hero-mini-drops .mini-drop-card:nth-child(n+5) {
      display: none !important;
    }
    .mini-drop-card {
      display: inline-flex;
      align-items: center;
      gap: 0.85rem;
      background: rgba(7, 10, 16, 0.85);
      backdrop-filter: blur(14px);
      -webkit-backdrop-filter: blur(14px);
      border: 1px solid rgba(212, 175, 55, 0.35);
      padding: 0.55rem 0.95rem 0.55rem 0.6rem;
      cursor: pointer;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.8);
      transition: transform var(--transition), border-color var(--transition), box-shadow var(--transition);
      user-select: none;
    }
    .mini-drop-card:hover {
      transform: translateY(-4px);
      border-color: var(--doom-bright);
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.95), 0 0 20px var(--doom-glow);
    }
    .mini-drop-card:hover .mini-drop-thumb img {
      transform: scale(1.1);
    }
    /* Scaled by +60% from 44px to 70px */
    .mini-drop-thumb {
      width: 70px;
      height: 70px;
      border: 1px solid rgba(16, 185, 129, 0.5);
      overflow: hidden;
      background: #000;
      flex-shrink: 0;
    }
    .mini-drop-thumb img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
      transition: transform 0.4s ease;
    }
    .mini-drop-info {
      display: flex;
      flex-direction: column;
      text-align: left;
    }
    .mini-drop-tag {
      font-family: var(--font-mono);
      font-size: 0.66rem;
      letter-spacing: 0.16em;
      color: var(--doom-bright);
      font-weight: 700;
      text-transform: uppercase;
      line-height: 1.1;
    }
    .mini-drop-title {
      font-family: var(--font-serif);
      font-size: 0.88rem;
      letter-spacing: 0.04em;
      color: var(--cream);
      white-space: nowrap;
      font-weight: 700;
      line-height: 1.25;
      margin: 0.12rem 0;
    }
    .mini-drop-price {
      font-family: var(--font-mono);
      font-size: 0.82rem;
      color: var(--gold-bright);
      font-weight: 700;
      line-height: 1.1;
    }
    /* Scaled by +60% from 22px to 30px */
    .mini-drop-add {
      width: 30px;
      height: 30px;
      border-radius: 50%;
      border: 1px solid var(--doom-emerald);
      background: rgba(16, 185, 129, 0.22);
      color: var(--doom-bright);
      font-family: var(--font-mono);
      font-size: 1.15rem;
      line-height: 1;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.2s ease;
      margin-left: 0.35rem;
      padding: 0;
    }
    .mini-drop-add:hover {
      background: var(--doom-bright);
      color: #000;
      box-shadow: 0 0 12px var(--doom-bright);
      transform: scale(1.15);
    }
    @keyframes highlightPulse {
      0% { box-shadow: 0 0 0 rgba(16, 185, 129, 0); transform: scale(1); }
      50% { box-shadow: 0 0 45px var(--doom-bright); transform: scale(1.025); border-color: var(--gold-bright); }
      100% { box-shadow: 0 0 0 rgba(16, 185, 129, 0); transform: scale(1); }
    }
    .product-card.highlight-pulse {
      animation: highlightPulse 1.6s ease-out;
    }

    .hero-bottom-bar {
      position: relative;
      z-index: 3;
      text-align: center;
      margin-bottom: 0.8rem;
    }

    .hero-sub {
      font-family: var(--font-serif);
      font-size: clamp(0.85rem, 1.5vw, 1.15rem);
      letter-spacing: 0.28em;
      text-transform: uppercase;
      color: var(--cream-dim);
      margin-bottom: 1.1rem;
      text-shadow: 0 2px 10px rgba(0,0,0,0.9);
    }

    .hero-scroll-btn {
      display: inline-flex;
      flex-direction: column;
      align-items: center;
      gap: 0.4rem;
      color: var(--cream-dim);
      text-decoration: none;
      font-family: var(--font-mono);
      font-size: 0.72rem;
      letter-spacing: 0.25em;
      text-transform: uppercase;
      padding: 0.65rem 1.8rem;
      background: rgba(9, 12, 18, 0.78);
      border: 1px solid rgba(212, 175, 55, 0.35);
      transition: all var(--transition);
      box-shadow: 0 0 25px rgba(0,0,0,0.8);
    }
    .hero-scroll-btn:hover {
      color: var(--gold-bright);
      border-color: var(--doom-bright);
      transform: translateY(-3px);
      box-shadow: 0 0 35px var(--doom-glow);
    }
    .scroll-arrow {
      color: var(--doom-bright);
      animation: floatArrow 1.8s ease-in-out infinite;
    }

    @keyframes floatArrow {
      0%, 100% { transform: translateY(0); }
      50% { transform: translateY(5px); }
    }
    @keyframes blinkDot {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.2; }
    }

    /* ==========================================================================
       2. ACTIVE DROPS SHOWCASE (The Merch Storefront)
       ========================================================================== */
    .showcase-section {
      position: relative;
      padding: 6.5rem 0 5.5rem;
      background: linear-gradient(180deg, var(--bg-black) 0%, var(--bg-charcoal) 25%, var(--bg-slate) 70%, var(--bg-black) 100%);
      border-top: 1px solid rgba(16, 185, 129, 0.3);
      overflow: hidden;
    }

    #drops-bg-canvas {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: 1;
      opacity: 0.4;
    }

    .showcase-container {
      position: relative;
      z-index: 2;
    }

    .showcase-title-row {
      text-align: center;
      max-width: 820px;
      margin: 0 auto 3.5rem;
    }
    .showcase-badge {
      display: inline-block;
      font-family: var(--font-mono);
      font-size: 0.72rem;
      letter-spacing: 0.28em;
      text-transform: uppercase;
      color: var(--doom-bright);
      border: 1px solid var(--doom-border);
      background: rgba(5, 150, 105, 0.1);
      padding: 0.35rem 1.25rem;
      margin-bottom: 1.2rem;
    }
    .showcase-heading {
      font-family: var(--font-display);
      font-size: clamp(1.9rem, 4.2vw, 3.4rem);
      letter-spacing: 0.12em;
      line-height: 1.15;
      margin-bottom: 1rem;
    }
    .showcase-subheading {
      font-family: var(--font-serif);
      font-size: clamp(0.92rem, 1.5vw, 1.15rem);
      line-height: 1.7;
      color: var(--cream-dim);
      letter-spacing: 0.03em;
    }

    /* Currency Switcher Bar */
    .store-controls-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 1.25rem;
      margin-bottom: 2.5rem;
      padding: 0.9rem 1.4rem;
      background: rgba(8, 12, 19, 0.85);
      border: 1px solid rgba(212, 175, 55, 0.25);
    }
    .controls-label {
      font-family: var(--font-mono);
      font-size: 0.75rem;
      letter-spacing: 0.2em;
      text-transform: uppercase;
      color: var(--cream-dim);
    }
    .currency-switch-group {
      display: inline-flex;
      gap: 0.4rem;
      background: #05070a;
      padding: 0.25rem;
      border: 1px solid rgba(16, 185, 129, 0.3);
    }
    .currency-btn {
      font-family: var(--font-mono);
      font-size: 0.75rem;
      letter-spacing: 0.15em;
      padding: 0.45rem 1.1rem;
      background: transparent;
      border: none;
      color: var(--cream-dim);
      cursor: pointer;
      transition: all var(--transition);
    }
    .currency-btn.active {
      background: var(--doom-emerald);
      color: #fff;
      box-shadow: 0 0 15px var(--doom-glow);
    }

    /* Drops Grid & Shopify Product Cards */
    .drops-grid, .shopify-drops-container {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 2.2rem;
      width: 100%;
    }
    .shopify-product-card {
      background: var(--bg-card);
      border: 1px solid rgba(212, 175, 55, 0.25);
      box-shadow: 0 15px 45px rgba(0, 0, 0, 0.85);
      padding: 1.25rem;
      transition: transform var(--transition), border-color var(--transition), box-shadow var(--transition);
      position: relative;
    }
    .shopify-product-card:hover, .shopify-product-card.highlight-pulse {
      transform: translateY(-6px);
      border-color: var(--doom-bright);
      box-shadow: 0 20px 55px rgba(0, 0, 0, 0.95), 0 0 35px var(--doom-glow);
    }

    /* Mockup Zoom Button + Lightbox */
    .mockup-zoom-btn {
      position: absolute;
      top: calc(1.25rem + 10px);
      left: calc(1.25rem + 10px);
      z-index: 5;
      width: 42px;
      height: 42px;
      display: flex;
      align-items: center;
      justify-content: center;
      background: rgba(7, 8, 11, 0.85);
      border: 1px solid #d4af37;
      color: #f5d77f;
      cursor: pointer;
      transition: all 0.2s ease;
      box-shadow: 0 4px 16px rgba(0,0,0,0.6);
    }
    .mockup-zoom-btn:hover { background: #d4af37; color: #050507; box-shadow: 0 0 18px rgba(212,175,55,0.6); }
    .mockup-zoom-btn svg { width: 20px; height: 20px; }
    .zoom-lightbox {
      position: fixed;
      inset: 0;
      z-index: 2147483000;
      background: rgba(3, 4, 7, 0.96);
      display: none;
      align-items: center;
      justify-content: center;
      overflow: hidden;
      touch-action: none;
    }
    .zoom-lightbox.is-open { display: flex; }
    .zoom-lightbox img {
      max-width: 94vw;
      max-height: 86vh;
      object-fit: contain;
      transform-origin: center center;
      transition: transform 0.15s ease-out;
      cursor: zoom-in;
      user-select: none;
      -webkit-user-drag: none;
      border: 1px solid rgba(212,175,55,0.3);
    }
    .zoom-lightbox img.is-zoomed { cursor: grab; transition: none; }
    .zoom-lb-close, .zoom-lb-ctrl {
      position: absolute;
      background: rgba(7, 8, 11, 0.9);
      border: 1px solid #d4af37;
      color: #f5d77f;
      font-family: var(--font-mono);
      cursor: pointer;
      z-index: 2;
    }
    .zoom-lb-close { top: 18px; right: 18px; width: 46px; height: 46px; font-size: 22px; }
    .zoom-lb-controls { position: absolute; bottom: 22px; left: 50%; transform: translateX(-50%); display: flex; gap: 10px; z-index: 2; }
    .zoom-lb-controls .zoom-lb-ctrl { position: static; width: 46px; height: 46px; font-size: 20px; }
    .zoom-lb-hint { position: absolute; top: 26px; left: 50%; transform: translateX(-50%); font-family: var(--font-mono); font-size: 0.68rem; letter-spacing: 0.2em; color: var(--cream-dim); text-transform: uppercase; white-space: nowrap; }
    @media (max-width: 600px) {
      .mockup-zoom-btn { width: 38px; height: 38px; }
      .zoom-lb-hint { font-size: 0.58rem; top: 80px; }
    }

    /* Product Card */
    .product-card {
      background: var(--bg-card);
      border: 1px solid rgba(212, 175, 55, 0.25);
      box-shadow: 0 15px 45px rgba(0,0,0,0.85);
      display: flex;
      flex-direction: column;
      transition: transform var(--transition), border-color var(--transition), box-shadow var(--transition);
      position: relative;
    }
    .product-card:hover {
      transform: translateY(-6px);
      border-color: var(--doom-bright);
      box-shadow: 0 20px 55px rgba(0, 0, 0, 0.95), 0 0 35px var(--doom-glow);
    }

    /* View Switcher Tabs inside Card (Mockup / Art Print / Zoom) */
    .card-view-tabs {
      display: flex;
      border-bottom: 1px solid rgba(212, 175, 55, 0.2);
      background: #06090e;
    }
    .card-view-tab {
      flex: 1;
      padding: 0.6rem 0.4rem;
      background: transparent;
      border: none;
      color: var(--cream-dim);
      font-family: var(--font-mono);
      font-size: 0.66rem;
      letter-spacing: 0.15em;
      text-transform: uppercase;
      cursor: pointer;
      border-bottom: 2px solid transparent;
      transition: all var(--transition);
    }
    .card-view-tab.active {
      color: var(--gold-bright);
      border-bottom-color: var(--doom-bright);
      background: rgba(16, 185, 129, 0.08);
    }

    /* Card Media Box */
    .card-media {
      position: relative;
      width: 100%;
      aspect-ratio: 1 / 1;
      background: #030407;
      overflow: hidden;
    }
    .card-img {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      opacity: 0;
      transition: opacity 0.3s ease, transform 0.6s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .card-img.active {
      opacity: 1;
    }
    .product-card:hover .card-img.active {
      transform: scale(1.04);
    }

    .card-badge-box {
      position: absolute;
      top: 14px;
      left: 14px;
      z-index: 5;
      display: flex;
      flex-direction: column;
      gap: 0.35rem;
    }
    .card-badge {
      font-family: var(--font-mono);
      font-size: 0.62rem;
      letter-spacing: 0.18em;
      text-transform: uppercase;
      padding: 0.25rem 0.65rem;
      background: rgba(4, 7, 10, 0.88);
      border: 1px solid var(--doom-emerald);
      color: var(--doom-bright);
      box-shadow: 0 4px 15px rgba(0,0,0,0.8);
    }
    .card-badge.gold {
      border-color: var(--gold-primary);
      color: var(--gold-bright);
    }

    /* Card Details */
    .card-body {
      padding: 1.6rem 1.4rem 1.4rem;
      display: flex;
      flex-direction: column;
      flex-grow: 1;
    }
    .card-edition {
      font-family: var(--font-mono);
      font-size: 0.68rem;
      letter-spacing: 0.22em;
      text-transform: uppercase;
      color: var(--doom-bright);
      margin-bottom: 0.5rem;
    }
    .card-title {
      font-family: var(--font-serif);
      font-size: 1.25rem;
      letter-spacing: 0.05em;
      line-height: 1.3;
      margin-bottom: 0.75rem;
      color: var(--cream);
    }
    .card-desc {
      font-family: var(--font-serif);
      font-size: 0.88rem;
      line-height: 1.6;
      color: var(--cream-dim);
      margin-bottom: 1.2rem;
      flex-grow: 1;
    }
    .card-specs {
      display: flex;
      gap: 0.8rem;
      margin-bottom: 1.4rem;
      padding-top: 0.8rem;
      border-top: 1px solid rgba(255,255,255,0.06);
    }
    .spec-item {
      font-family: var(--font-mono);
      font-size: 0.66rem;
      letter-spacing: 0.12em;
      color: var(--gold-bright);
    }

    /* Card Action Footer */
    .card-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.9rem;
      margin-top: auto;
    }
    .card-price-box {
      display: flex;
      flex-direction: column;
    }
    .price-label {
      font-family: var(--font-mono);
      font-size: 0.6rem;
      letter-spacing: 0.2em;
      color: var(--cream-dim);
      text-transform: uppercase;
    }
    .card-price {
      font-family: var(--font-mono);
      font-size: 1.35rem;
      font-weight: 700;
      color: var(--gold-bright);
    }

    .btn-buy {
      flex: 1;
      padding: 0.8rem 1rem;
      background: var(--doom-deep);
      border: 1px solid var(--doom-emerald);
      color: #fff;
      font-family: var(--font-mono);
      font-size: 0.76rem;
      letter-spacing: 0.22em;
      text-transform: uppercase;
      cursor: pointer;
      transition: all var(--transition);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 0.5rem;
      box-shadow: 0 0 15px rgba(16, 185, 129, 0.2);
    }
    .btn-buy:hover {
      background: var(--doom-bright);
      color: #000;
      font-weight: 700;
      box-shadow: 0 0 25px var(--doom-glow);
    }

    /* ==========================================================================
       3. FOOTER
       ========================================================================== */
    .site-footer {
      background: #020306;
      border-top: 1px solid rgba(212, 175, 55, 0.3);
      padding: 5rem 0 3.5rem;
      position: relative;
    }
    .footer-content {
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      gap: 1.6rem;
    }
    .footer-logo {
      width: 76px;
      height: 76px;
      border-radius: 50%;
      border: 1px solid var(--doom-emerald);
      overflow: hidden;
      box-shadow: 0 0 25px var(--doom-glow);
    }
    .footer-logo img {
      width: 100%;
      height: 100%;
      object-fit: cover;
    }
    .footer-title {
      font-family: var(--font-display);
      font-size: 1.8rem;
      letter-spacing: 0.22em;
    }
    .footer-legal {
      font-family: var(--font-mono);
      font-size: 0.74rem;
      letter-spacing: 0.15em;
      color: var(--cream-dim);
      max-width: 680px;
      line-height: 1.7;
    }
    .footer-copy {
      font-family: var(--font-mono);
      font-size: 0.68rem;
      letter-spacing: 0.2em;
      color: #64748b;
      margin-top: 1rem;
    }

    /* ==========================================================================
       4. SLIDE-OUT CART DRAWER & MODAL
       ========================================================================== */
    .cart-drawer-overlay {
      position: fixed;
      inset: 0;
      background: rgba(0,0,0,0.75);
      backdrop-filter: blur(8px);
      z-index: 100000;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.35s ease;
    }
    .cart-drawer-overlay.is-active {
      opacity: 1;
      pointer-events: auto;
    }
    .cart-drawer {
      position: fixed;
      top: 0;
      right: 0;
      width: 420px;
      max-width: 90vw;
      height: 100vh;
      background: #070a10;
      border-left: 1px solid var(--gold-primary);
      box-shadow: -10px 0 50px rgba(0,0,0,0.9);
      z-index: 100001;
      transform: translateX(100%);
      transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1);
      display: flex;
      flex-direction: column;
    }
    .cart-drawer.is-active {
      transform: translateX(0);
    }
    .cart-header {
      padding: 1.4rem;
      border-bottom: 1px solid rgba(212, 175, 55, 0.25);
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .cart-title {
      font-family: var(--font-serif);
      font-size: 1.15rem;
      letter-spacing: 0.15em;
      color: var(--gold-bright);
    }
    .cart-close-btn {
      background: transparent;
      border: none;
      color: var(--cream-dim);
      font-family: var(--font-mono);
      font-size: 1.2rem;
      cursor: pointer;
      transition: color var(--transition);
    }
    .cart-close-btn:hover {
      color: #fff;
    }
    .cart-items-wrap {
      flex: 1;
      overflow-y: auto;
      padding: 1.4rem;
    }
    .cart-item {
      display: flex;
      gap: 1rem;
      padding-bottom: 1.2rem;
      margin-bottom: 1.2rem;
      border-bottom: 1px solid rgba(255,255,255,0.06);
    }
    .cart-item-thumb {
      width: 72px;
      height: 72px;
      object-fit: cover;
      border: 1px solid var(--gold-primary);
    }
    .cart-item-info {
      flex: 1;
    }
    .cart-item-name {
      font-family: var(--font-serif);
      font-size: 0.92rem;
      color: var(--cream);
      margin-bottom: 0.3rem;
    }
    .cart-item-price {
      font-family: var(--font-mono);
      font-size: 0.85rem;
      color: var(--gold-bright);
    }
    .cart-footer {
      padding: 1.4rem;
      border-top: 1px solid rgba(212, 175, 55, 0.25);
      background: #05070c;
    }
    .cart-subtotal-row {
      display: flex;
      justify-content: space-between;
      font-family: var(--font-mono);
      font-size: 0.95rem;
      margin-bottom: 1rem;
      color: var(--cream);
    }
    .btn-checkout {
      width: 100%;
      padding: 0.9rem;
      background: var(--doom-bright);
      border: none;
      color: #000;
      font-family: var(--font-mono);
      font-size: 0.82rem;
      letter-spacing: 0.2em;
      font-weight: 700;
      text-transform: uppercase;
      cursor: pointer;
      transition: all var(--transition);
      box-shadow: 0 0 25px var(--doom-glow);
    }
    .btn-checkout:hover {
      background: #fff;
      box-shadow: 0 0 35px #fff;
    }

    /* Responsive adjustments */
    @media (max-width: 900px) {
      .hero-section {
        padding-top: 2.2rem !important;
        padding-bottom: 1.2rem !important;
        padding-left: 0.5rem !important;
        padding-right: 0.5rem !important;
        overflow-x: hidden !important;
      }
      .hero-bottom-bar {
        width: 100% !important;
        max-width: 100% !important;
        margin-bottom: 0.5rem !important;
        box-sizing: border-box !important;
      }
      .hero-sub {
        font-size: 0.64rem !important;
        letter-spacing: 0.12em !important;
        margin-bottom: 0.45rem !important;
        white-space: nowrap !important;
        text-align: center !important;
      }
      .hero-mini-drops-wrap {
        width: 100% !important;
        max-width: 100% !important;
        margin: 0 auto 0.65rem !important;
        padding: 0 !important;
        box-sizing: border-box !important;
        overflow: hidden !important;
      }
      .hero-mini-drops-wrap::-webkit-scrollbar {
        display: none !important;
      }
      .hero-mini-drops {
        display: grid !important;
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        gap: 0.45rem !important;
        width: 100% !important;
        max-width: 360px !important;
        margin: 0 auto !important;
        justify-content: center !important;
        padding: 0 !important;
        box-sizing: border-box !important;
      }
      /* ENFORCE: On Mobile, strictly only the first 2 products are visible (even if 10+ are input) */
      .hero-mini-drops .mini-drop-card:nth-child(n+3) {
        display: none !important;
      }
      .mini-drop-card {
        display: flex !important;
        align-items: center !important;
        gap: 0.4rem !important;
        padding: 0.35rem 0.45rem 0.35rem 0.35rem !important;
        min-width: 0 !important;
        width: 100% !important;
        box-sizing: border-box !important;
        overflow: hidden !important;
      }
      .mini-drop-thumb {
        width: 46px !important;
        height: 46px !important;
        min-width: 46px !important;
        flex-shrink: 0 !important;
      }
      .mini-drop-info {
        flex: 1 1 0% !important;
        min-width: 0 !important;
        overflow: hidden !important;
      }
      .mini-drop-tag {
        font-size: 0.52rem !important;
        letter-spacing: 0.1em !important;
        line-height: 1 !important;
        white-space: nowrap !important;
        overflow: hidden !important;
        text-overflow: ellipsis !important;
        display: block !important;
      }
      .mini-drop-title {
        font-size: 0.62rem !important;
        line-height: 1.15 !important;
        white-space: normal !important;
        display: -webkit-box !important;
        -webkit-line-clamp: 2 !important;
        -webkit-box-orient: vertical !important;
        overflow: hidden !important;
        margin: 0.06rem 0 !important;
        word-break: break-word !important;
      }
      .mini-drop-price {
        font-size: 0.66rem !important;
        line-height: 1 !important;
        white-space: nowrap !important;
        display: block !important;
      }
      .mini-drop-add {
        width: 24px !important;
        height: 24px !important;
        min-width: 24px !important;
        font-size: 0.9rem !important;
        margin-left: 0.1rem !important;
        flex-shrink: 0 !important;
      }
      .hero-scroll-btn {
        padding: 0.45rem 1.2rem !important;
        font-size: 0.65rem !important;
      }
      .hero-logo-patch {
        width: 66px !important;
        margin-bottom: 0.4rem !important;
      }
    }
    @media (max-width: 600px) {
      .drops-grid {
        grid-template-columns: 1fr;
      }
      .hero-tagline-box {
        flex-direction: column;
        gap: 0.4rem;
        padding: 0.4rem 1rem;
      }
      .card-specs {
        flex-direction: column;
        gap: 0.3rem;
      }
    }
  </style>
</head>
<body>

  <!-- Film Grain Overlay -->
  <div class="film-grain" aria-hidden="true"></div>


  <!-- Product Sticky Banner (appears on scroll into drops) -->
  <aside class="product-sticky-banner" id="sticky-banner" aria-label="Quick Navigation">
    <div class="banner-inner">
      <span class="banner-diamond" aria-hidden="true">✦</span>
      <span class="banner-text">DUNESDAY • DECEMBER 18, 2026 • 2 WORLDS COLLIDE • FREE NORTH AMERICAN SHIPPING ON ORDERS $50+</span>
      <span class="banner-diamond" aria-hidden="true">✦</span>
    </div>
  </aside>

  <!-- ==========================================================================
       1. HERO SECTION: 3D DOOMSDAY THRONE ROOM (MAIN FEATURE - UNOBSTRUCTED)
       ========================================================================== -->
  <section class="hero-section" id="hero">
    <canvas id="hero-canvas"></canvas>
    <div class="hero-vignette" aria-hidden="true"></div>

    <!-- Top: Official Emblem & Tagline Badge -->
    <div class="hero-top-bar">
      <div class="hero-logo-patch deco-frame" title="DUNESDAY.CA Official Emblem">
        <picture>
          <source srcset="assets/logo-dunesday.webp" type="image/webp">
          <img src="assets/logo-dunesday.jpg" alt="DUNESDAY Official Emblem">
        </picture>
      </div>

      <div class="hero-tagline-box deco-frame">
        <span class="hero-tagline">TWO WORLDS COLLIDE</span>
        <span class="hero-tagline-pill">DECEMBER 18, 2026</span>
      </div>
    </div>

    <!-- Center is 100% Unobstructed to showcase the 3D Doomsday Throne Room -->

    <!-- Bottom: Sub-line, Quick Drops Preview & Scroll CTA -->
    <div class="hero-bottom-bar">
      <p class="hero-sub">COMMEMORATIVE DROPS • DEC 18, 2026</p>

      <!-- Featured Mini Drops Dock (Top Section) -->
      <div class="hero-mini-drops-wrap" aria-label="Featured Commemorative Drops Preview">
        <div class="hero-mini-drops">
          <!-- Drop 01 -->
          <div class="mini-drop-card deco-frame" onclick="quickViewDrop('15558955860277')">
            <div class="mini-drop-thumb">
              <img src="assets/mockup-15558955860277.jpg" alt="The Rift of the Sands — Dunesday Commemorative Tee" loading="eager">
            </div>
            <div class="mini-drop-info">
              <span class="mini-drop-tag">DROP 01</span>
              <span class="mini-drop-title">Rift of Sands Tee</span>
              <span class="mini-drop-price" id="mini-15558955860277-price">$34.67 CAD</span>
            </div>
            <button class="mini-drop-add" onclick="event.stopPropagation(); quickAddShopifyProduct('15558955860277')" title="Add Drop 01 to Cart" aria-label="Add Drop 01 to Cart">+</button>
          </div>

          <!-- Drop 02 -->
          <div class="mini-drop-card deco-frame" onclick="quickViewDrop('15558948946229')">
            <div class="mini-drop-thumb">
              <img src="assets/mockup-15558948946229.jpg" alt="The Eclipse of the Sands — Dunesday Commemorative Hoodie" loading="eager">
            </div>
            <div class="mini-drop-info">
              <span class="mini-drop-tag">DROP 02</span>
              <span class="mini-drop-title">Eclipse Hoodie</span>
              <span class="mini-drop-price" id="mini-15558948946229-price">$49.63 CAD</span>
            </div>
            <button class="mini-drop-add" onclick="event.stopPropagation(); quickAddShopifyProduct('15558948946229')" title="Add Drop 02 to Cart" aria-label="Add Drop 02 to Cart">+</button>
          </div>

          <!-- Drop 03 -->
          <div class="mini-drop-card deco-frame" onclick="quickViewDrop('15558939541813')">
            <div class="mini-drop-thumb">
              <img src="assets/mockup-15558939541813.jpg" alt="The Monarch of the Sands — Dunesday Commemorative Tee" loading="eager">
            </div>
            <div class="mini-drop-info">
              <span class="mini-drop-tag">DROP 03</span>
              <span class="mini-drop-title">Monarch Tee</span>
              <span class="mini-drop-price" id="mini-15558939541813-price">$34.67 CAD</span>
            </div>
            <button class="mini-drop-add" onclick="event.stopPropagation(); quickAddShopifyProduct('15558939541813')" title="Add Drop 03 to Cart" aria-label="Add Drop 03 to Cart">+</button>
          </div>

          <!-- Drop 04 -->
          <div class="mini-drop-card deco-frame" onclick="quickViewDrop('15558961529141')">
            <div class="mini-drop-thumb">
              <img src="assets/mockup-15558961529141.jpg" alt="The Citadel of the Sands — Dunesday Commemorative Hoodie" loading="eager">
            </div>
            <div class="mini-drop-info">
              <span class="mini-drop-tag">DROP 04</span>
              <span class="mini-drop-title">Citadel Hoodie</span>
              <span class="mini-drop-price" id="mini-15558961529141-price">$49.82 CAD</span>
            </div>
            <button class="mini-drop-add" onclick="event.stopPropagation(); quickAddShopifyProduct('15558961529141')" title="Add Drop 04 to Cart" aria-label="Add Drop 04 to Cart">+</button>
          </div>
        </div>
      </div>

      <a href="#drops" class="hero-scroll-btn deco-frame" aria-label="Scroll to Commemorative Drops">
        <span>ENTER THE MERCH VAULT</span>
        <span class="scroll-arrow">▼</span>
      </a>
    </div>
  </section>

  <!-- ==========================================================================
       2. ACTIVE DROPS SHOWCASE (The Merch Storefront)
       ========================================================================== -->
  <section class="showcase-section" id="drops">
    <!-- Dynamic Three.js Particle Field Canvas -->
    <canvas id="drops-bg-canvas"></canvas>

    <div class="container showcase-container">
      <div class="showcase-title-row">
        <div class="showcase-badge">COMMEMORATIVE COMMERCE • STRICTLY LIMITED RUN</div>
        <h2 class="showcase-heading collide-gradient-text">THE OFFICIAL DUNESDAY DROPS</h2>

      </div>

      <!-- Currency Switcher Bar -->
      <div class="store-controls-bar deco-frame">
        <div class="controls-label">
          <span style="color: var(--doom-bright); margin-right: 0.5rem;">✦</span>
          <span>CURRENCY SELECTOR:</span>
        </div>
        <div class="currency-switch-group">
          <button class="currency-btn active" id="btn-cad" onclick="switchCurrency('CAD')">CAD ($)</button>
          <button class="currency-btn" id="btn-usd" onclick="switchCurrency('USD')">USD ($)</button>
        </div>
      </div>

      <!-- Real Shopify Products Grid -->
      <div class="shopify-drops-container">
        <!-- Drop 01: The Rift of the Sands Tee -->
        <div class="shopify-product-card deco-frame" data-shopify-id="15558955860277">
          <button type="button" class="mockup-zoom-btn" onclick="openMockupZoom('15558955860277')" title="Zoom in" aria-label="Zoom in on product mockup"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/><line x1="11" y1="8" x2="11" y2="14"/><line x1="8" y1="11" x2="14" y2="11"/></svg></button>
          <div id='product-component-1796076275081'></div>
        </div>

        <!-- Drop 02: The Eclipse of the Sands Hoodie -->
        <div class="shopify-product-card deco-frame" data-shopify-id="15558948946229">
          <button type="button" class="mockup-zoom-btn" onclick="openMockupZoom('15558948946229')" title="Zoom in" aria-label="Zoom in on product mockup"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/><line x1="11" y1="8" x2="11" y2="14"/><line x1="8" y1="11" x2="14" y2="11"/></svg></button>
          <div id='product-component-1796077391450'></div>
        </div>

        <!-- Drop 03: The Monarch of the Sands Tee -->
        <div class="shopify-product-card deco-frame" data-shopify-id="15558939541813">
          <button type="button" class="mockup-zoom-btn" onclick="openMockupZoom('15558939541813')" title="Zoom in" aria-label="Zoom in on product mockup"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/><line x1="11" y1="8" x2="11" y2="14"/><line x1="8" y1="11" x2="14" y2="11"/></svg></button>
          <div id='product-component-1796077428658'></div>
        </div>

        <!-- Drop 04: The Citadel of the Sands Hoodie -->
        <div class="shopify-product-card deco-frame" data-shopify-id="15558961529141">
          <button type="button" class="mockup-zoom-btn" onclick="openMockupZoom('15558961529141')" title="Zoom in" aria-label="Zoom in on product mockup"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/><line x1="11" y1="8" x2="11" y2="14"/><line x1="8" y1="11" x2="14" y2="11"/></svg></button>
          <div id='product-component-1796077451510'></div>
        </div>      </div>
    </div>
  </section>

  <!-- ==========================================================================
       3. FOOTER
       ========================================================================== -->
  <footer class="site-footer" role="contentinfo">
    <div class="container footer-content">
      <div class="footer-logo">
        <img src="assets/logo-dunesday.jpg" alt="Dunesday Atelier Seal">
      </div>
      <div class="footer-title collide-gradient-text">DUNESDAY • 12.18.26</div>
      <p class="footer-legal">
        Dunesday.ca is an independent celebratory tribute atelier owned by Black Luminosity and Shinobi Media. All commemorative apparel is designed as limited fan homages to the cinematic releases of December 18, 2026.
      </p>
      <div class="footer-copy">
        © 2026 DUNESDAY ATELIER • ALL RIGHTS RESERVED • BLACK LUMINOSITY
      </div>
    </div>
  </footer>

  <!-- Slide-out Cart Drawer -->
  <!-- Mockup Zoom Lightbox -->
  <div class="zoom-lightbox" id="zoom-lightbox" role="dialog" aria-modal="true" aria-label="Product mockup zoom">
    <span class="zoom-lb-hint">Tap / scroll / pinch to zoom • drag to pan</span>
    <button type="button" class="zoom-lb-close" onclick="closeMockupZoom()" aria-label="Close zoom">✕</button>
    <img id="zoom-lightbox-img" src="" alt="Product mockup close-up" draggable="false">
    <div class="zoom-lb-controls">
      <button type="button" class="zoom-lb-ctrl" onclick="zoomStep(-0.5)" aria-label="Zoom out">−</button>
      <button type="button" class="zoom-lb-ctrl" onclick="zoomReset()" aria-label="Reset zoom">⟲</button>
      <button type="button" class="zoom-lb-ctrl" onclick="zoomStep(0.5)" aria-label="Zoom in">+</button>
    </div>
  </div>

  <div class="cart-drawer-overlay" id="cart-overlay" onclick="toggleCart(false)"></div>
  <aside class="cart-drawer" id="cart-drawer" aria-label="Shopping Cart">
    <div class="cart-header">
      <div class="cart-title">ARCHIVE VAULT (CART)</div>
      <button class="cart-close-btn" onclick="toggleCart(false)" aria-label="Close Cart">✕</button>
    </div>
    <div class="cart-items-wrap" id="cart-items">
      <p style="font-family: var(--font-mono); font-size: 0.8rem; color: var(--cream-dim); text-align: center; margin-top: 2rem;">
        Your archive vault is currently empty.
      </p>
    </div>
    <div class="cart-footer">
      <div class="cart-subtotal-row">
        <span>SUBTOTAL:</span>
        <span id="cart-subtotal">$0.00 CAD</span>
      </div>
      <button class="btn-checkout" onclick="alert('Proceeding to encrypted secure checkout.')">PROCEED TO CHECKOUT</button>
    </div>
  </aside>

  <!-- ==========================================================================
       JAVASCRIPT: INTERACTIVE THREE.JS SCENES & STORE COMMERCE LOGIC
       ========================================================================== -->
  <script>
    /* ==========================================================================
       1. STORE COMMERCE: MULTI-CURRENCY, VIEW SWITCHER & CART
       ========================================================================== */
    let currentCurrency = 'CAD';

    /* Mockup Zoom Lightbox: wheel, pinch, double-tap and drag-to-pan (desktop + mobile) */
    const zoomState = { scale: 1, x: 0, y: 0 };
    const zoomPointers = new Map();
    let zoomPinchStart = null, zoomPanStart = null, zoomLastTap = 0, zoomMoved = false;
    function zoomApply() {
      const img = document.getElementById('zoom-lightbox-img');
      if (zoomState.scale <= 1) { zoomState.scale = 1; zoomState.x = 0; zoomState.y = 0; }
      zoomState.scale = Math.min(zoomState.scale, 5);
      img.style.transform = 'translate(' + zoomState.x + 'px,' + zoomState.y + 'px) scale(' + zoomState.scale + ')';
      img.classList.toggle('is-zoomed', zoomState.scale > 1);
    }
    function zoomStep(d) { zoomState.scale += d; zoomApply(); }
    function zoomReset() { zoomState.scale = 1; zoomApply(); }
    function openMockupZoom(id) {
      const img = document.getElementById('zoom-lightbox-img');
      img.src = 'assets/mockup-' + id + '.jpg';
      zoomReset();
      document.getElementById('zoom-lightbox').classList.add('is-open');
      document.body.style.overflow = 'hidden';
    }
    function closeMockupZoom() {
      document.getElementById('zoom-lightbox').classList.remove('is-open');
      document.body.style.overflow = '';
      zoomPointers.clear();
    }
    (function initZoomLightbox() {
      const lb = document.getElementById('zoom-lightbox');
      const img = document.getElementById('zoom-lightbox-img');
      if (!lb || !img) return;
      document.addEventListener('keydown', e => { if (e.key === 'Escape' && lb.classList.contains('is-open')) closeMockupZoom(); });
      lb.addEventListener('click', e => { if (e.target === lb) closeMockupZoom(); });
      lb.addEventListener('wheel', e => {
        e.preventDefault();
        zoomState.scale += e.deltaY < 0 ? 0.25 : -0.25;
        zoomApply();
      }, { passive: false });
      img.addEventListener('pointerdown', e => {
        img.setPointerCapture(e.pointerId);
        zoomPointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
        zoomMoved = false;
        if (zoomPointers.size === 2) {
          const p = Array.from(zoomPointers.values());
          zoomPinchStart = { d: Math.hypot(p[0].x - p[1].x, p[0].y - p[1].y), s: zoomState.scale };
        } else {
          zoomPanStart = { x: e.clientX - zoomState.x, y: e.clientY - zoomState.y };
        }
      });
      img.addEventListener('pointermove', e => {
        if (!zoomPointers.has(e.pointerId)) return;
        zoomPointers.set(e.pointerId, { x: e.clientX, y: e.clientY });
        if (zoomPointers.size === 2 && zoomPinchStart) {
          const p = Array.from(zoomPointers.values());
          const d = Math.hypot(p[0].x - p[1].x, p[0].y - p[1].y);
          zoomState.scale = zoomPinchStart.s * (d / zoomPinchStart.d);
          zoomMoved = true;
          zoomApply();
        } else if (zoomPointers.size === 1 && zoomPanStart && zoomState.scale > 1) {
          zoomState.x = e.clientX - zoomPanStart.x;
          zoomState.y = e.clientY - zoomPanStart.y;
          zoomMoved = true;
          zoomApply();
        }
      });
      const end = e => {
        zoomPointers.delete(e.pointerId);
        if (zoomPointers.size < 2) zoomPinchStart = null;
        if (zoomPointers.size === 1) {
          const p = Array.from(zoomPointers.values())[0];
          zoomPanStart = { x: p.x - zoomState.x, y: p.y - zoomState.y };
        }
        if (zoomPointers.size === 0 && !zoomMoved && e.type === 'pointerup') {
          const now = Date.now();
          // Single click/tap toggles 2.5x zoom
          if (now - zoomLastTap > 250) { zoomState.scale = zoomState.scale > 1 ? 1 : 2.5; zoomApply(); }
          zoomLastTap = now;
        }
      };
      img.addEventListener('pointerup', end);
      img.addEventListener('pointercancel', end);
    })();

    function switchCurrency(curr) {
      currentCurrency = curr;
      document.getElementById('btn-cad').classList.toggle('active', curr === 'CAD');
      document.getElementById('btn-usd').classList.toggle('active', curr === 'USD');

      const prices = {
        '15558955860277': { cad: '.67 CAD', usd: '.40 USD' },
        '15558948946229': { cad: '.63 CAD', usd: '.50 USD' },
        '15558939541813': { cad: '.67 CAD', usd: '.40 USD' },
        '15558961529141': { cad: '.82 CAD', usd: '.60 USD' }
      };

      for (const [id, p] of Object.entries(prices)) {
        const el = document.getElementById('mini-' + id + '-price');
        if (el) el.textContent = curr === 'CAD' ? p.cad : p.usd;
      }

      if (window.dunesdayShopifyUI && window.dunesdayShopifyUI.components) {
        const moneyFmt = curr === 'CAD' ? '%24%7B%7Bamount%7D%7D%20CAD' : '%24%7B%7Bamount%7D%7D%20USD';
        if (window.dunesdayShopifyUI.components.product) {
          window.dunesdayShopifyUI.components.product.forEach(comp => comp.updateConfig({ moneyFormat: moneyFmt }));
        }
        if (window.dunesdayShopifyUI.components.cart && window.dunesdayShopifyUI.components.cart[0]) {
          window.dunesdayShopifyUI.components.cart[0].updateConfig({ moneyFormat: moneyFmt });
        }
      }
    }

    function quickViewDrop(id) {
      const card = document.querySelector('.shopify-product-card[data-shopify-id="' + id + '"]');
      if (card) {
        card.scrollIntoView({ behavior: 'smooth', block: 'center' });
        card.classList.add('highlight-pulse');
        setTimeout(() => card.classList.remove('highlight-pulse'), 1800);
      } else {
        const drops = document.getElementById('drops');
        if (drops) drops.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }

    function quickAddShopifyProduct(id) {
      try {
        if (window.dunesdayShopifyUI && window.dunesdayShopifyUI.components && window.dunesdayShopifyUI.components.product) {
          const comp = window.dunesdayShopifyUI.components.product.find(c => String(c.id) === String(id));
          if (comp) {
            comp.addVariantToCart(comp.selectedVariant, 1);
            return;
          }
        }
      } catch (e) {}
      quickViewDrop(id);
    }

    function toggleCart(open) {
      try {
        if (window.dunesdayShopifyUI && window.dunesdayShopifyUI.components && window.dunesdayShopifyUI.components.cart && window.dunesdayShopifyUI.components.cart[0]) {
          const cartComp = window.dunesdayShopifyUI.components.cart[0];
          if (open) {
            cartComp.open();
          } else {
            cartComp.close();
          }
          return;
        }
      } catch (e) {}
    }

    /* Shopify Buy Button Modal Description Purifier:
       Strips printful/factory specs (cotton, taped neck, blanks) and stray citation chips,
       keeping only the rich commemorative lore and styling notes. */
    function triggerPurifyModal() {
      let attempts = 0;
      const timer = setInterval(() => {
        attempts++;
        purifyModalDescription();
        if (attempts > 25) clearInterval(timer);
      }, 80);
    }

    function purifyModalDescription() {
      const modalIframes = document.querySelectorAll('iframe[name*="modal"], .shopify-buy-frame--modal');
      modalIframes.forEach(iframe => {
        try {
          const doc = iframe.contentDocument || iframe.contentWindow.document;
          if (!doc) return;
          const descEl = doc.querySelector('.shopify-buy__product-description');
          if (descEl) {
            descEl.querySelectorAll('.source-inline-chip-container').forEach(el => el.remove());
            const forbidden = ['taped neck', 'cotton', 'blank product', 'fabric weight', 'double seam', 'dark color speckles'];
            descEl.querySelectorAll('p, li').forEach(node => {
              const text = node.textContent.toLowerCase();
              if (forbidden.some(f => text.includes(f))) {
                node.remove();
              }
            });
          }
        } catch (e) {}
      });
    }

    const modalObserver = new MutationObserver((mutations) => {
      for (const m of mutations) {
        for (const node of m.addedNodes) {
          if (node.tagName === 'IFRAME' && ((node.name && node.name.includes('modal')) || (node.className && node.className.includes('modal')))) {
            node.addEventListener('load', () => triggerPurifyModal());
            triggerPurifyModal();
          }
        }
      }
    });
    modalObserver.observe(document.body, { childList: true, subtree: true });

    (function () {
      var scriptURL = 'https://sdks.shopifycdn.com/buy-button/latest/buy-button-storefront.min.js';
      if (window.ShopifyBuy && window.ShopifyBuy.UI) {
        ShopifyBuyInit();
      } else {
        var script = document.createElement('script');
        script.async = true;
        script.src = scriptURL;
        (document.getElementsByTagName('head')[0] || document.getElementsByTagName('body')[0]).appendChild(script);
        script.onload = ShopifyBuyInit;
      }

      function ShopifyBuyInit() {
        var client = ShopifyBuy.buildClient({
          domain: 'b2thf1-tc.myshopify.com',
          storefrontAccessToken: 'e5063ccdcd19da58e0beace94f2662b8',
        });
        ShopifyBuy.UI.onReady(client).then(function (ui) {
          window.dunesdayShopifyUI = ui;

          var commonOptions = {
            "product": {
              "buttonDestination": "cart",
              "contents": {
                "img": true,
                "imgWithCarousel": false,
                "title": true,
                "variantTitle": false,
                "price": true,
                "options": true,
                "quantity": false,
                "button": true,
                "buttonWithQuantity": false,
                "description": false
              },
              "templates": {
                "button": '<div class="action-btn-group" style="display:flex; flex-direction:column; gap:10px; width:100%; margin-top:14px;"><button class="shopify-buy__btn" data-element="product.button" style="width:100%;">Add to cart</button><button type="button" class="btn-product-details" data-element="product.detailsBtn" style="width:100%; font-family:Cinzel,serif; font-size:12px; font-weight:700; letter-spacing:0.18em; text-transform:uppercase; color:#f5d77f; background:transparent; border:1px solid rgba(212,175,55,0.5); padding:10px 18px; cursor:pointer; transition:all 0.2s ease;">✦ View Product Details</button></div>'
              },
              "DOMEvents": {
                "click [data-element='product.detailsBtn']": function(evt) {
                  this.openModal();
                  triggerPurifyModal();
                }
              },
              "styles": {
                "product": {
                  "max-width": "100%",
                  "margin-left": "0px",
                  "margin-bottom": "0px",
                  "text-align": "center"
                },
                "img": {
                  "border-radius": "0px",
                  "border": "1px solid rgba(212, 175, 55, 0.2)",
                  "box-shadow": "0 8px 30px rgba(0,0,0,0.8)"
                },
                "title": {
                  "font-family": "Cinzel, serif",
                  "font-size": "1.12rem",
                  "font-weight": "700",
                  "color": "#f2eee3",
                  "letter-spacing": "0.08em",
                  "text-transform": "uppercase",
                  "margin-top": "16px",
                  "margin-bottom": "8px",
                  "line-height": "1.4"
                },
                "price": {
                  "font-family": "Space Mono, monospace",
                  "font-size": "1.25rem",
                  "color": "#f5d77f",
                  "font-weight": "700",
                  "margin-bottom": "14px"
                },
                "options": {
                  "margin-bottom": "14px"
                },
                "select": {
                  "font-family": "Space Mono, monospace",
                  "font-size": "12px",
                  "letter-spacing": "0.1em",
                  "text-transform": "uppercase",
                  "color": "#f2eee3",
                  "background-color": "#07080b",
                  "border": "1px solid rgba(212, 175, 55, 0.4)",
                  "border-radius": "0px",
                  "padding": "10px 14px",
                  ":focus": {
                    "border-color": "#10b981",
                    "outline": "none"
                  }
                },
                "button": {
                  "font-family": "Cinzel, serif",
                  "font-weight": "700",
                  "font-size": "13px",
                  "letter-spacing": "0.18em",
                  "text-transform": "uppercase",
                  "color": "#050507",
                  "background": "linear-gradient(135deg, #fceda6 0%, #d4af37 50%, #8f6c18 100%)",
                  ":hover": {
                    "background": "#f5d77f",
                    "color": "#000",
                    "box-shadow": "0 0 20px rgba(212, 175, 55, 0.6)"
                  },
                  ":focus": {
                    "background": "#f5d77f"
                  },
                  "border-radius": "0px",
                  "padding-top": "12px",
                  "padding-bottom": "12px",
                  "border": "1px solid #f5d77f"
                }
              },
              "text": {
                "button": "Add to cart"
              }
            },
            "modalProduct": {
              "contents": {
                "img": true,
                "imgWithCarousel": false,
                "title": true,
                "variantTitle": false,
                "price": true,
                "options": true,
                "button": false,
                "buttonWithQuantity": true,
                "description": true
              },
              "styles": {
                "product": {
                  "@media (min-width: 601px)": {
                    "max-width": "100%",
                    "margin-left": "0px",
                    "margin-bottom": "0px"
                  },
                  "background-color": "#0c0e12",
                  "border": "1px solid #d4af37",
                  "box-shadow": "0 25px 80px rgba(0, 0, 0, 0.95)"
                },
                "img": {
                  "border-radius": "0px",
                  "border": "1px solid rgba(212, 175, 55, 0.3)"
                },
                "title": {
                  "font-family": "Cinzel, serif",
                  "font-size": "1.35rem",
                  "color": "#f2eee3",
                  "letter-spacing": "0.08em",
                  "text-transform": "uppercase"
                },
                "price": {
                  "font-family": "Space Mono, monospace",
                  "font-size": "1.3rem",
                  "color": "#f5d77f",
                  "font-weight": "700"
                },
                "description": {
                  "font-family": "Space Mono, monospace",
                  "color": "#c8c4bc",
                  "font-size": "0.88rem",
                  "line-height": "1.6"
                },
                "select": {
                  "font-family": "Space Mono, monospace",
                  "color": "#f2eee3",
                  "background-color": "#07080b",
                  "border": "1px solid rgba(212, 175, 55, 0.4)",
                  "border-radius": "0px"
                },
                "quantityInput": {
                  "font-family": "Space Mono, monospace",
                  "color": "#f2eee3",
                  "background-color": "#07080b",
                  "border": "1px solid rgba(212, 175, 55, 0.4)",
                  "border-radius": "0px"
                },
                "button": {
                  "font-family": "Cinzel, serif",
                  "font-weight": "bold",
                  "font-size": "13px",
                  "letter-spacing": "0.18em",
                  "text-transform": "uppercase",
                  "color": "#050507",
                  "background": "linear-gradient(135deg, #fceda6 0%, #d4af37 50%, #8f6c18 100%)",
                  ":hover": {
                    "background": "#f5d77f",
                    "color": "#000",
                    "box-shadow": "0 0 20px rgba(212, 175, 55, 0.6)"
                  },
                  "border-radius": "0px",
                  "padding-top": "12px",
                  "padding-bottom": "12px",
                  "border": "1px solid #f5d77f"
                }
              },
              "text": {
                "button": "Add to cart"
              }
            },
            "cart": {
              "styles": {
                "button": {
                  "font-family": "Cinzel, serif",
                  "font-weight": "bold",
                  "font-size": "14px",
                  "letter-spacing": "0.18em",
                  "text-transform": "uppercase",
                  "color": "#050507",
                  "background": "linear-gradient(135deg, #fceda6 0%, #d4af37 50%, #8f6c18 100%)",
                  ":hover": {
                    "background": "#f5d77f",
                    "color": "#000",
                    "box-shadow": "0 0 25px rgba(212, 175, 55, 0.6)"
                  },
                  "border-radius": "0px",
                  "padding-top": "14px",
                  "padding-bottom": "14px",
                  "border": "1px solid #f5d77f"
                },
                "cart": {
                  "background-color": "#0c0e12",
                  "border-left": "1px solid #d4af37",
                  "box-shadow": "-10px 0 50px rgba(0,0,0,0.9)"
                },
                "header": { "color": "#f2eee3" },
                "footer": { "background-color": "#07080b", "border-top": "1px solid rgba(212, 175, 55, 0.2)" },
                "title": { "color": "#f2eee3", "font-family": "Cinzel, serif", "letter-spacing": "0.12em" },
                "subtotalText": { "color": "#f2eee3", "font-family": "Space Mono, monospace" },
                "subtotal": { "color": "#f5d77f", "font-family": "Space Mono, monospace", "font-weight": "700" },
                "notice": { "color": "#989389", "font-family": "Space Mono, monospace", "font-size": "11px" },
                "item": {
                  "color": "#f2eee3",
                  "font-family": "Cinzel, serif"
                }
              },
              "text": {
                "title": "Merch Vault Cart",
                "total": "Subtotal",
                "button": "Checkout"
              }
            },
            "toggle": {
              "styles": {
                "toggle": {
                  "font-family": "Space Mono, monospace",
                  "background-color": "#0c0e12",
                  "border": "1px solid #d4af37",
                  "box-shadow": "0 4px 20px rgba(212, 175, 55, 0.3)",
                  ":hover": { "background-color": "#151922" }
                },
                "count": { "color": "#f5d77f", ":hover": { "color": "#fff" } },
                "iconPath": { "fill": "#d4af37" }
              }
            }
          };

          var productList = [
            { id: '15558955860277', node: document.getElementById('product-component-1796076275081') },
            { id: '15558948946229', node: document.getElementById('product-component-1796077391450') },
            { id: '15558939541813', node: document.getElementById('product-component-1796077428658') },
            { id: '15558961529141', node: document.getElementById('product-component-1796077451510') }
          ];

          productList.forEach(function (prod) {
            if (prod.node) {
              ui.createComponent('product', {
                id: prod.id,
                node: prod.node,
                moneyFormat: '%24%7B%7Bamount%7D%7D%20CAD',
                options: commonOptions
              });
            }
          });
        });
      }
    })();

    // Sticky Banner on Scroll
    window.addEventListener('scroll', () => {
      const banner = document.getElementById('sticky-banner');
      const dropsSec = document.getElementById('drops');
      if (!banner || !dropsSec) return;

      const rect = dropsSec.getBoundingClientRect();
      if (rect.top <= 60 && rect.bottom >= 100) {
        banner.classList.add('is-visible');
      } else {
        banner.classList.remove('is-visible');
      }
    }, { passive: true });

    /* ==========================================================================
       2. HERO 3D SCENE: DOOMSDAY THRONE ROOM (MAIN FEATURE)
          MATCHING EXACT HIGH-FIDELITY DETAIL LEVEL OF BLACKLUMINOSITY.COM
          - Volumetric Sweeping Searchlights (God Rays)
          - Procedural Obsidian Marble Floor with Gold Inlay Grid
          - 6 Pairs of Towering Fluted Gothic Pillars & Ribbed Arches
          - Monolithic Titanium & Emerald Velvet Throne
          - Sculpted Doctor Doom Titanium Mask with Glowing Emerald Scan Eyes
          - Massive Gothic Arched Window Framing the Multiversal Incursion:
            * Rotating Accretion Disks (Emerald + Spice Gold)
            * Pulsing Tesseract Core
            * Twin Glowing Arrakis Suns
          - Twin Ceremonial Pedestal Braziers with Volumetric Emerald Fire
          - Dynamic Green Flickering Point Lights
          - Undulating Emerald Velvet Banners
          - 950+ Ambient Drifting Spice & Emerald Stardust Motes
          - Cinematic Smooth Camera Dampening + Responsive Mouse/Touch Parallax
       ========================================================================== */
    (function initDoomsdayThroneRoom() {
      const canvas = document.getElementById('hero-canvas');
      if (!canvas || typeof THREE === 'undefined') return;

      const scene = new THREE.Scene();
      // Castle Doom Atmospheric Fog: Inky obsidian with emerald undertones
      scene.fog = new THREE.FogExp2(0x040608, 0.024);

      const camera = new THREE.PerspectiveCamera(46, window.innerWidth / window.innerHeight, 0.1, 140);
      
      let baseCamY = 2.4;
      let baseCamZ = 12.8;

      const renderer = new THREE.WebGLRenderer({
        canvas: canvas,
        antialias: true,
        alpha: true,
        powerPreference: 'high-performance'
      });
      renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

      function updateLayout() {
        const aspect = window.innerWidth / window.innerHeight;
        camera.aspect = aspect;
        camera.updateProjectionMatrix();
        renderer.setSize(window.innerWidth, window.innerHeight);

        // Responsive framing for mobile portrait, tablet & widescreen desktop
        if (aspect < 0.75) {
          baseCamZ = 18.0;
          baseCamY = 3.2;
        } else if (aspect < 1.1) {
          baseCamZ = 14.8;
          baseCamY = 2.7;
        } else {
          baseCamZ = 12.2;
          baseCamY = 2.2;
        }
        camera.position.set(0, baseCamY, baseCamZ);
      }
      updateLayout();
      window.addEventListener('resize', updateLayout);

      // --- LIGHTING SETUP (Castle Doom / Multiversal Convergence) ---
      const ambientLight = new THREE.AmbientLight(0x0a1612, 1.4);
      scene.add(ambientLight);

      // Distant pale cold directional light from the multiversal rift
      const dirLight = new THREE.DirectionalLight(0xe2fbf5, 1.2);
      dirLight.position.set(-8, 18, 14);
      scene.add(dirLight);

      // Emerald throne underglow
      const throneUnderglow = new THREE.PointLight(0x10b981, 3.5, 30);
      throneUnderglow.position.set(0, -1.8, -9.5);
      scene.add(throneUnderglow);

      // Warm Arrakis spice amber top light
      const spiceTopLight = new THREE.PointLight(0xf59e0b, 2.0, 36);
      spiceTopLight.position.set(0, 14, -4);
      scene.add(spiceTopLight);

      // --- PROCEDURAL TEXTURES ---
      // 1. Procedural Obsidian Marble Floor Tile Texture with Gold Inlay Grid
      function createObsidianTileTexture() {
        const texCanvas = document.createElement('canvas');
        texCanvas.width = 1024;
        texCanvas.height = 1024;
        const ctx = texCanvas.getContext('2d');

        // Dark obsidian base
        ctx.fillStyle = '#06080d';
        ctx.fillRect(0, 0, 1024, 1024);

        const tileSize = 128;
        for (let x = 0; x < 1024; x += tileSize) {
          for (let y = 0; y < 1024; y += tileSize) {
            // Subtle marble noise shade
            const shade = 8 + Math.floor(Math.random() * 8);
            ctx.fillStyle = 'rgb(' + shade + ',' + (shade + 3) + ',' + (shade + 6) + ')';
            ctx.fillRect(x + 2, y + 2, tileSize - 4, tileSize - 4);

            // Fine gold corner accents
            ctx.fillStyle = '#94762d';
            ctx.fillRect(x + 4, y + 4, 6, 6);
            ctx.fillRect(x + tileSize - 10, y + 4, 6, 6);
            ctx.fillRect(x + 4, y + tileSize - 10, 6, 6);
            ctx.fillRect(x + tileSize - 10, y + tileSize - 10, 6, 6);

            // Subtle emerald runic diamond in center of alternating tiles
            if ((x / tileSize + y / tileSize) % 2 === 0) {
              ctx.strokeStyle = 'rgba(16, 185, 129, 0.4)';
              ctx.lineWidth = 1.5;
              ctx.beginPath();
              ctx.moveTo(x + tileSize / 2, y + 20);
              ctx.lineTo(x + tileSize - 20, y + tileSize / 2);
              ctx.lineTo(x + tileSize / 2, y + tileSize - 20);
              ctx.lineTo(x + 20, y + tileSize / 2);
              ctx.closePath();
              ctx.stroke();
            }
          }
        }

        // Gold inlay border grid lines
        ctx.strokeStyle = '#d4af37';
        ctx.lineWidth = 2;
        for (let x = 0; x <= 1024; x += tileSize) {
          ctx.beginPath();
          ctx.moveTo(x, 0);
          ctx.lineTo(x, 1024);
          ctx.stroke();
        }
        for (let y = 0; y <= 1024; y += tileSize) {
          ctx.beginPath();
          ctx.moveTo(0, y);
          ctx.lineTo(1024, y);
          ctx.stroke();
        }

        const texture = new THREE.CanvasTexture(texCanvas);
        texture.wrapS = THREE.RepeatWrapping;
        texture.wrapT = THREE.RepeatWrapping;
        texture.repeat.set(6, 8);
        return texture;
      }

      const floorTexture = createObsidianTileTexture();

      // --- MATERIALS ---
      const floorMat = new THREE.MeshStandardMaterial({
        map: floorTexture,
        roughness: 0.15,
        metalness: 0.85
      });

      const pillarMat = new THREE.MeshStandardMaterial({
        color: 0x0a0e16,
        roughness: 0.65,
        metalness: 0.35
      });

      const throneMetalMat = new THREE.MeshStandardMaterial({
        color: 0x141b25,
        roughness: 0.28,
        metalness: 0.85
      });

      const goldTrimMat = new THREE.MeshStandardMaterial({
        color: 0xd4af37,
        roughness: 0.25,
        metalness: 0.9,
        emissive: 0x3d2b06,
        emissiveIntensity: 0.35
      });

      const emeraldVelvetMat = new THREE.MeshStandardMaterial({
        color: 0x064e3b,
        roughness: 0.45,
        metalness: 0.3,
        emissive: 0x042f24,
        emissiveIntensity: 0.45
      });

      const doomGlowMat = new THREE.MeshBasicMaterial({
        color: 0x10b981
      });

      // --- 1. POLISHED OBSIDIAN TILE FLOOR ---
      const floorGeo = new THREE.PlaneGeometry(36, 48, 1, 1);
      floorGeo.rotateX(-Math.PI / 2);
      const floorMesh = new THREE.Mesh(floorGeo, floorMat);
      floorMesh.position.y = -2.8;
      scene.add(floorMesh);

      // Central Imperial Emerald Aisle Runner
      const aisleGeo = new THREE.PlaneGeometry(5.2, 48);
      aisleGeo.rotateX(-Math.PI / 2);
      const aisleMat = new THREE.MeshStandardMaterial({
        color: 0x022c22,
        roughness: 0.8,
        metalness: 0.15
      });
      const aisleMesh = new THREE.Mesh(aisleGeo, aisleMat);
      aisleMesh.position.set(0, -2.78, 0);
      scene.add(aisleMesh);

      // Polished gold borders along the aisle
      const borderGeo = new THREE.BoxGeometry(0.14, 0.04, 48);
      const borderL = new THREE.Mesh(borderGeo, goldTrimMat);
      borderL.position.set(-2.6, -2.76, 0);
      scene.add(borderL);
      const borderR = new THREE.Mesh(borderGeo, goldTrimMat);
      borderR.position.set(2.6, -2.76, 0);
      scene.add(borderR);

      // --- 2. COLONNADE: 6 PAIRS OF TOWERING FLUTED GOTHIC PILLARS & ARCHES ---
      const colonnadeGroup = new THREE.Group();
      scene.add(colonnadeGroup);

      const pillarHeight = 17;
      const pillarRadius = 0.58;
      const pillarCountPerSide = 6;
      const pillarSpacing = 4.2;
      const sideDistance = 5.4;

      function createPillar(x, z) {
        const pGroup = new THREE.Group();
        pGroup.position.set(x, -2.8, z);

        // Stepped base plinth
        const baseGeo1 = new THREE.BoxGeometry(1.6, 0.45, 1.6);
        const baseMesh1 = new THREE.Mesh(baseGeo1, pillarMat);
        baseMesh1.position.y = 0.225;
        pGroup.add(baseMesh1);

        const baseGeo2 = new THREE.CylinderGeometry(0.85, 0.95, 0.35, 8);
        const baseMesh2 = new THREE.Mesh(baseGeo2, pillarMat);
        baseMesh2.position.y = 0.6;
        pGroup.add(baseMesh2);

        // Gold collar ring
        const collarGeo = new THREE.CylinderGeometry(0.72, 0.72, 0.15, 16);
        const collarMesh = new THREE.Mesh(collarGeo, goldTrimMat);
        collarMesh.position.y = 0.85;
        pGroup.add(collarMesh);

        // Fluted column shaft
        const shaftGeo = new THREE.CylinderGeometry(pillarRadius * 0.9, pillarRadius, pillarHeight, 16);
        const shaftMesh = new THREE.Mesh(shaftGeo, pillarMat);
        shaftMesh.position.y = pillarHeight / 2 + 0.9;
        pGroup.add(shaftMesh);

        // Gold upper collar
        const topCollarGeo = new THREE.CylinderGeometry(0.72, 0.72, 0.15, 16);
        const topCollar = new THREE.Mesh(topCollarGeo, goldTrimMat);
        topCollar.position.y = pillarHeight + 0.85;
        pGroup.add(topCollar);

        // Capital header block
        const capGeo = new THREE.BoxGeometry(1.7, 0.9, 1.7);
        const capMesh = new THREE.Mesh(capGeo, pillarMat);
        capMesh.position.y = pillarHeight + 1.35;
        pGroup.add(capMesh);

        return pGroup;
      }

      for (let i = 0; i < pillarCountPerSide; i++) {
        const zPos = -i * pillarSpacing + 5;
        colonnadeGroup.add(createPillar(-sideDistance, zPos));
        colonnadeGroup.add(createPillar(sideDistance, zPos));

        // Ribbed Gothic Arch spanning across the ceiling
        const archGeo = new THREE.TorusGeometry(sideDistance, 0.22, 8, 24, Math.PI);
        const archMesh = new THREE.Mesh(archGeo, pillarMat);
        archMesh.position.set(0, 11.8, zPos);
        colonnadeGroup.add(archMesh);
      }

      // --- 3. SWEEPING VOLUMETRIC THEATRICAL SEARCHLIGHTS (BLACKLUMINOSITY SIGNATURE) ---
      const searchlightsGroup = new THREE.Group();
      scene.add(searchlightsGroup);

      function createVolumetricBeam(colorHex, x, y, z, coneRadius, coneHeight, opacity) {
        const beamGeo = new THREE.ConeGeometry(coneRadius, coneHeight, 20, 1, true);
        beamGeo.translate(0, coneHeight / 2, 0);
        const beamMat = new THREE.MeshBasicMaterial({
          color: colorHex,
          transparent: true,
          opacity: opacity,
          blending: THREE.AdditiveBlending,
          side: THREE.DoubleSide,
          depthWrite: false
        });
        const mesh = new THREE.Mesh(beamGeo, beamMat);
        mesh.position.set(x, y, z);
        searchlightsGroup.add(mesh);
        return mesh;
      }

      // 4 sweeping theatrical beams traversing the throne room
      const beamEmeraldL = createVolumetricBeam(0x10b981, -4.5, -2.5, -10.0, 3.2, 36, 0.28); // Latverian Emerald
      const beamEmeraldR = createVolumetricBeam(0x059669, 4.5, -2.5, -10.0, 3.2, 36, 0.28);  // Latverian Emerald
      const beamGoldL = createVolumetricBeam(0xf6c867, -7.0, -2.5, 0.0, 3.8, 40, 0.22);     // Arrakis Spice Gold
      const beamGoldR = createVolumetricBeam(0xf59e0b, 7.0, -2.5, 0.0, 3.8, 40, 0.22);      // Arrakis Spice Amber

      // --- 4. DOCTOR DOOM'S MONOLITHIC TITANIUM & EMERALD THRONE ---
      const throneGroup = new THREE.Group();
      throneGroup.position.set(0, -2.8, -11.0);
      scene.add(throneGroup);

      // Multi-Tiered Elevated Royal Dais (3 Stepped Levels)
      const step1 = new THREE.Mesh(new THREE.BoxGeometry(7.6, 0.35, 5.8), pillarMat);
      step1.position.set(0, 0.175, 0.6);
      throneGroup.add(step1);

      const step2 = new THREE.Mesh(new THREE.BoxGeometry(6.0, 0.35, 4.6), pillarMat);
      step2.position.set(0, 0.525, 0.2);
      throneGroup.add(step2);

      const step3 = new THREE.Mesh(new THREE.BoxGeometry(4.6, 0.35, 3.6), throneMetalMat);
      step3.position.set(0, 0.875, -0.2);
      throneGroup.add(step3);

      // Gold step nosing trims
      const stepTrim = new THREE.Mesh(new THREE.BoxGeometry(4.65, 0.08, 0.1), goldTrimMat);
      stepTrim.position.set(0, 1.05, 1.6);
      throneGroup.add(stepTrim);

      // Throne Base Seat Structure
      const seatBase = new THREE.Mesh(new THREE.BoxGeometry(2.5, 0.95, 1.9), throneMetalMat);
      seatBase.position.set(0, 1.55, -0.4);
      throneGroup.add(seatBase);

      // Emerald Velvet Cushion
      const cushion = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.22, 1.6), emeraldVelvetMat);
      cushion.position.set(0, 2.05, -0.4);
      throneGroup.add(cushion);

      // Armrests (Titanium with Gold Caps & Gargoyle Terminals)
      const armL = new THREE.Mesh(new THREE.BoxGeometry(0.38, 0.65, 1.9), throneMetalMat);
      armL.position.set(-1.3, 2.15, -0.4);
      throneGroup.add(armL);
      const armR = new THREE.Mesh(new THREE.BoxGeometry(0.38, 0.65, 1.9), throneMetalMat);
      armR.position.set(1.3, 2.15, -0.4);
      throneGroup.add(armR);

      const armCapL = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.18, 0.42), goldTrimMat);
      armCapL.position.set(-1.3, 2.52, 0.45);
      throneGroup.add(armCapL);
      const armCapR = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.18, 0.42), goldTrimMat);
      armCapR.position.set(1.3, 2.52, 0.45);
      throneGroup.add(armCapR);

      // Massive Towering Faceted Backrest
      const backrest = new THREE.Mesh(new THREE.BoxGeometry(2.4, 4.8, 0.38), throneMetalMat);
      backrest.position.set(0, 4.25, -1.25);
      throneGroup.add(backrest);

      const backCushion = new THREE.Mesh(new THREE.BoxGeometry(1.9, 4.0, 0.16), emeraldVelvetMat);
      backCushion.position.set(0, 4.15, -1.05);
      throneGroup.add(backCushion);

      // Crown Crest of the Throne (Faceted Stepped Spires)
      const crestCenter = new THREE.Mesh(new THREE.ConeGeometry(0.65, 1.7, 4), goldTrimMat);
      crestCenter.position.set(0, 7.15, -1.25);
      crestCenter.rotation.y = Math.PI / 4;
      throneGroup.add(crestCenter);

      const crestL = new THREE.Mesh(new THREE.ConeGeometry(0.45, 1.2, 4), goldTrimMat);
      crestL.position.set(-0.9, 6.85, -1.25);
      crestL.rotation.y = Math.PI / 4;
      throneGroup.add(crestL);

      const crestR = new THREE.Mesh(new THREE.ConeGeometry(0.45, 1.2, 4), goldTrimMat);
      crestR.position.set(0.9, 6.85, -1.25);
      crestR.rotation.y = Math.PI / 4;
      throneGroup.add(crestR);

      // Sculpted Doctor Doom Mask Insignia on Backrest
      const maskGroup = new THREE.Group();
      maskGroup.position.set(0, 4.8, -0.92);
      throneGroup.add(maskGroup);

      const maskFace = new THREE.Mesh(new THREE.OctahedronGeometry(0.48, 1), throneMetalMat);
      maskFace.scale.set(1.0, 1.35, 0.42);
      maskGroup.add(maskFace);

      // Glowing Eyes of Doom (Latverian Emerald Luminescence)
      const eyeL = new THREE.Mesh(new THREE.PlaneGeometry(0.14, 0.055), doomGlowMat);
      eyeL.position.set(-0.17, 0.09, 0.23);
      maskGroup.add(eyeL);
      const eyeR = new THREE.Mesh(new THREE.PlaneGeometry(0.14, 0.055), doomGlowMat);
      eyeR.position.set(0.17, 0.09, 0.23);
      maskGroup.add(eyeR);

      // Rotating Runic Halo Energy Ring above the Throne
      const haloRing = new THREE.Mesh(
        new THREE.TorusGeometry(1.6, 0.04, 8, 32),
        new THREE.MeshBasicMaterial({ color: 0x10b981, wireframe: true, transparent: true, opacity: 0.75 })
      );
      haloRing.position.set(0, 7.5, -1.25);
      haloRing.rotation.x = Math.PI / 3;
      throneGroup.add(haloRing);

      // --- 5. TWIN CEREMONIAL PEDESTAL BRAZIERS (Volumetric Green Fire) ---
      const brazierLeft = new THREE.Group();
      brazierLeft.position.set(-3.4, -1.8, -8.8);
      scene.add(brazierLeft);

      const brazierRight = new THREE.Group();
      brazierRight.position.set(3.4, -1.8, -8.8);
      scene.add(brazierRight);

      function buildBrazier(group) {
        const ped = new THREE.Mesh(new THREE.CylinderGeometry(0.38, 0.52, 1.3, 8), pillarMat);
        group.add(ped);

        const basin = new THREE.Mesh(new THREE.CylinderGeometry(0.9, 0.42, 0.6, 12), goldTrimMat);
        basin.position.y = 0.75;
        group.add(basin);

        // Volumetric Fire Core (Stepped Cones)
        const fireCore = new THREE.Mesh(new THREE.ConeGeometry(0.45, 1.1, 8), doomGlowMat);
        fireCore.position.y = 1.3;
        group.add(fireCore);

        return fireCore;
      }

      const fireCoreL = buildBrazier(brazierLeft);
      const fireCoreR = buildBrazier(brazierRight);

      // Dynamic Green Flickering Point Lights
      const fireLightL = new THREE.PointLight(0x10b981, 4.8, 20);
      fireLightL.position.set(-3.4, -0.4, -8.8);
      scene.add(fireLightL);

      const fireLightR = new THREE.PointLight(0x10b981, 4.8, 20);
      fireLightR.position.set(3.4, -0.4, -8.8);
      scene.add(fireLightR);

      // --- 6. COLOSSAL GOTHIC ARCH WINDOW FRAMING THE MULTIVERSAL INCURSION ---
      const windowGroup = new THREE.Group();
      windowGroup.position.set(0, 4.8, -15.5);
      scene.add(windowGroup);

      // Giant Arch Stone Frame
      const winOuterGeo = new THREE.TorusGeometry(6.2, 0.5, 12, 32, Math.PI);
      const winArch = new THREE.Mesh(winOuterGeo, pillarMat);
      windowGroup.add(winArch);

      // Tracery Spokes
      for (let s = 0; s < 5; s++) {
        const spokeAngle = (s / 4) * Math.PI;
        const spoke = new THREE.Mesh(new THREE.BoxGeometry(0.12, 6.2, 0.2), pillarMat);
        spoke.position.y = Math.sin(spokeAngle) * 3.1;
        spoke.position.x = Math.cos(spokeAngle) * 3.1;
        spoke.rotation.z = spokeAngle - Math.PI / 2;
        windowGroup.add(spoke);
      }

      // Outer Cosmic Sky Canvas / Nebula Disc behind the arch
      const cosmosDisc = new THREE.Mesh(
        new THREE.CircleGeometry(9.0, 32),
        new THREE.MeshBasicMaterial({ color: 0x031812, transparent: true, opacity: 0.9 })
      );
      cosmosDisc.position.z = -1.4;
      windowGroup.add(cosmosDisc);

      // Multiversal Incursion Rings spinning beyond Castle Doom
      const riftRing1 = new THREE.Mesh(
        new THREE.TorusGeometry(4.4, 0.12, 16, 48),
        new THREE.MeshBasicMaterial({ color: 0x10b981, wireframe: true, transparent: true, opacity: 0.85 })
      );
      riftRing1.position.z = -1.0;
      windowGroup.add(riftRing1);

      const riftRing2 = new THREE.Mesh(
        new THREE.TorusGeometry(3.4, 0.08, 16, 48),
        new THREE.MeshBasicMaterial({ color: 0xf6c867, wireframe: true, transparent: true, opacity: 0.7 })
      );
      riftRing2.position.z = -0.9;
      riftRing2.rotation.x = Math.PI / 4;
      windowGroup.add(riftRing2);

      const riftCore = new THREE.Mesh(
        new THREE.OctahedronGeometry(1.0, 0),
        new THREE.MeshBasicMaterial({ color: 0x00e5ff, wireframe: true })
      );
      riftCore.position.z = -0.8;
      windowGroup.add(riftCore);

      // Twin Arrakis Suns glowing in the cosmic distance
      const sunFarAmber = new THREE.Mesh(
        new THREE.SphereGeometry(1.3, 16, 16),
        new THREE.MeshBasicMaterial({ color: 0xf59e0b })
      );
      sunFarAmber.position.set(3.6, 2.4, -2.0);
      windowGroup.add(sunFarAmber);

      const sunFarGold = new THREE.Mesh(
        new THREE.SphereGeometry(0.8, 16, 16),
        new THREE.MeshBasicMaterial({ color: 0xfef08a })
      );
      sunFarGold.position.set(-3.5, 2.0, -2.1);
      windowGroup.add(sunFarGold);

      // --- 7. UNDULATING EMERALD VELVET TAPESTRY BANNERS ---
      const bannerCount = 4;
      const bannerMeshes = [];
      const bannerGeo = new THREE.PlaneGeometry(1.5, 7.0, 8, 24);

      const bannerMat = new THREE.MeshStandardMaterial({
        color: 0x064e3b,
        roughness: 0.55,
        metalness: 0.25,
        side: THREE.DoubleSide
      });

      for (let b = 0; b < bannerCount; b++) {
        const side = b % 2 === 0 ? -1 : 1;
        const zIdx = Math.floor(b / 2);
        const zPos = -zIdx * 5.2 - 1.5;

        const banner = new THREE.Mesh(bannerGeo.clone(), bannerMat);
        banner.position.set(side * 5.2, 4.2, zPos);
        banner.rotation.y = side * 0.15;
        scene.add(banner);
        bannerMeshes.push(banner);

        // Gold crossbar mounting
        const bar = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.045, 1.8), goldTrimMat);
        bar.rotation.z = Math.PI / 2;
        bar.position.set(side * 5.2, 7.7, zPos);
        scene.add(bar);
      }

      // --- 8. AMBIENT DRIFTING SPICE & EMERALD STARDUST PARTICLES ---
      const dustCount = 950;
      const dustGeo = new THREE.BufferGeometry();
      const dPositions = new Float32Array(dustCount * 3);
      const dColors = new Float32Array(dustCount * 3);
      const dSpeeds = new Float32Array(dustCount);

      const colEmerald = new THREE.Color(0x10b981);
      const colGold = new THREE.Color(0xf6c867);
      const colSpice = new THREE.Color(0x00e5ff);

      for (let i = 0; i < dustCount; i++) {
        dPositions[i * 3] = (Math.random() - 0.5) * 18;
        dPositions[i * 3 + 1] = Math.random() * 14 - 2.5;
        dPositions[i * 3 + 2] = (Math.random() - 0.5) * 28;

        const rand = Math.random();
        let c = colEmerald;
        if (rand > 0.6) c = colGold;
        else if (rand > 0.45) c = colSpice;

        dColors[i * 3] = c.r;
        dColors[i * 3 + 1] = c.g;
        dColors[i * 3 + 2] = c.b;

        dSpeeds[i] = 0.008 + Math.random() * 0.016;
      }

      dustGeo.setAttribute('position', new THREE.BufferAttribute(dPositions, 3));
      dustGeo.setAttribute('color', new THREE.BufferAttribute(dColors, 3));

      const dustMat = new THREE.PointsMaterial({
        size: 0.15,
        vertexColors: true,
        transparent: true,
        opacity: 0.85,
        blending: THREE.AdditiveBlending
      });
      const dustSystem = new THREE.Points(dustGeo, dustMat);
      scene.add(dustSystem);

      // --- 9. INTERACTIVE PARALLAX & MOBILE CONTROLS ---
      let mouseX = 0, mouseY = 0;
      let targetCamX = 0, targetCamY = baseCamY;

      window.addEventListener('mousemove', (e) => {
        const normX = (e.clientX / window.innerWidth) * 2 - 1;
        const normY = -(e.clientY / window.innerHeight) * 2 + 1;
        mouseX = normX;
        mouseY = normY;
        targetCamX = normX * 1.8;
        targetCamY = baseCamY + normY * 0.85;
      }, { passive: true });

      // Mobile Touch Drag Support
      let touchStartX = 0, touchStartY = 0;
      window.addEventListener('touchstart', (e) => {
        if (e.touches.length > 0) {
          touchStartX = e.touches[0].clientX;
          touchStartY = e.touches[0].clientY;
        }
      }, { passive: true });

      window.addEventListener('touchmove', (e) => {
        if (e.touches.length > 0) {
          const deltaX = (e.touches[0].clientX - touchStartX) / window.innerWidth;
          const deltaY = (e.touches[0].clientY - touchStartY) / window.innerHeight;
          targetCamX = deltaX * 3.0;
          targetCamY = baseCamY - deltaY * 1.6;
        }
      }, { passive: true });

      const clock = new THREE.Clock();

      // --- MAIN ANIMATION LOOP (EXACT BLACKLUMINOSITY CHOREOGRAPHY) ---
      function animate() {
        requestAnimationFrame(animate);
        const t = clock.getElapsedTime();

        // 1. Continuous Harmonic Cinematic Camera Pan
        const autoPanX = Math.sin(t * 0.12) * 1.6;
        const autoPanY = Math.cos(t * 0.16) * 0.45;
        const autoPanZ = Math.sin(t * 0.09) * 0.8;

        camera.position.x += ((targetCamX + autoPanX) - camera.position.x) * 0.05;
        camera.position.y += ((targetCamY + autoPanY) - camera.position.y) * 0.05;
        camera.position.z += ((baseCamZ + autoPanZ) - camera.position.z) * 0.05;
        camera.lookAt(Math.sin(t * 0.08) * 0.5, 2.5, -11.0);

        // 2. Sweeping Theatrical Searchlights (Crossing the throne room)
        beamEmeraldL.rotation.z = Math.sin(t * 0.32) * 0.38 + 0.18;
        beamEmeraldL.rotation.x = Math.cos(t * 0.22) * 0.28;

        beamEmeraldR.rotation.z = -Math.sin(t * 0.34 + 1.2) * 0.38 - 0.18;
        beamEmeraldR.rotation.x = Math.sin(t * 0.24) * 0.28;

        beamGoldL.rotation.z = Math.sin(t * 0.20 + 2.0) * 0.42;
        beamGoldL.rotation.x = -Math.cos(t * 0.28) * 0.25;

        beamGoldR.rotation.z = -Math.sin(t * 0.26 + 0.7) * 0.35 - 0.22;
        beamGoldR.rotation.x = Math.sin(t * 0.18) * 0.22;

        // 3. Flickering Ceremonial Braziers
        const flameNoiseL = Math.sin(t * 9.0) * 0.55 + Math.cos(t * 14.0) * 0.3;
        const flameNoiseR = Math.cos(t * 8.5) * 0.55 + Math.sin(t * 13.0) * 0.3;

        fireLightL.intensity = 4.6 + flameNoiseL;
        fireLightR.intensity = 4.6 + flameNoiseR;

        fireCoreL.scale.set(1.0 + flameNoiseL * 0.15, 1.0 + flameNoiseL * 0.25, 1.0 + flameNoiseL * 0.15);
        fireCoreR.scale.set(1.0 + flameNoiseR * 0.15, 1.0 + flameNoiseR * 0.25, 1.0 + flameNoiseR * 0.15);

        // 4. Undulating Silk Banners
        bannerMeshes.forEach((mesh, idx) => {
          const pos = mesh.geometry.attributes.position;
          for (let p = 0; p < pos.count; p++) {
            const y = pos.getY(p);
            const influence = Math.max(0, (3.5 - y) / 7.0);
            const wave = Math.sin(t * 2.6 + y * 1.1 + idx) * 0.2 * influence;
            pos.setZ(p, wave);
          }
          pos.needsUpdate = true;
        });

        // 5. Multiversal Rift Rings & Core Spinning
        riftRing1.rotation.z += 0.009;
        riftRing2.rotation.x += 0.013;
        riftCore.rotation.x += 0.022;
        riftCore.rotation.y += 0.028;
        riftCore.scale.setScalar(1.0 + Math.sin(t * 2.5) * 0.14);

        haloRing.rotation.z += 0.01;

        // Doom Mask Eyes Pulses
        const eyeGlow = 0.8 + Math.sin(t * 3.5) * 0.2;
        eyeL.scale.set(1.0, eyeGlow, 1.0);
        eyeR.scale.set(1.0, eyeGlow, 1.0);

        // 6. Ambient Stardust Motes Drifting
        const dArray = dustGeo.attributes.position.array;
        for (let i = 0; i < dustCount; i++) {
          dArray[i * 3 + 1] += Math.sin(t + i) * 0.004;
          dArray[i * 3 + 2] += dSpeeds[i];

          if (dArray[i * 3 + 2] > 12) {
            dArray[i * 3 + 2] = -14;
            dArray[i * 3] = (Math.random() - 0.5) * 18;
            dArray[i * 3 + 1] = Math.random() * 14 - 2.5;
          }
        }
        dustGeo.attributes.position.needsUpdate = true;

        renderer.render(scene, camera);
      }
      animate();
    })();

    /* ==========================================================================
       3. DYNAMIC THREE.JS MERCH SHOWCASE BACKGROUND CANVAS
       ========================================================================== */
    (function initDropsBgScene() {
      const canvas = document.getElementById('drops-bg-canvas');
      if (!canvas || typeof THREE === 'undefined') return;

      const scene = new THREE.Scene();
      const camera = new THREE.PerspectiveCamera(60, window.innerWidth / window.innerHeight, 0.1, 100);
      camera.position.z = 20;

      const renderer = new THREE.WebGLRenderer({
        canvas: canvas,
        antialias: false,
        alpha: true
      });
      renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.5));
      renderer.setSize(canvas.clientWidth, canvas.clientHeight);

      window.addEventListener('resize', () => {
        camera.aspect = canvas.clientWidth / canvas.clientHeight;
        camera.updateProjectionMatrix();
        renderer.setSize(canvas.clientWidth, canvas.clientHeight);
      });

      const count = 450;
      const geo = new THREE.BufferGeometry();
      const pos = new Float32Array(count * 3);
      const cols = new Float32Array(count * 3);

      const cGold = new THREE.Color(0xf5d77f);
      const cDoom = new THREE.Color(0x10b981);

      for (let i = 0; i < count; i++) {
        pos[i * 3] = (Math.random() - 0.5) * 45;
        pos[i * 3 + 1] = (Math.random() - 0.5) * 45;
        pos[i * 3 + 2] = (Math.random() - 0.5) * 20;

        const c = Math.random() > 0.5 ? cGold : cDoom;
        cols[i * 3] = c.r;
        cols[i * 3 + 1] = c.g;
        cols[i * 3 + 2] = c.b;
      }

      geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
      geo.setAttribute('color', new THREE.BufferAttribute(cols, 3));

      const mat = new THREE.PointsMaterial({
        size: 0.22,
        vertexColors: true,
        transparent: true,
        opacity: 0.45,
        blending: THREE.AdditiveBlending
      });
      const points = new THREE.Points(geo, mat);
      scene.add(points);

      function loop() {
        requestAnimationFrame(loop);
        points.rotation.y += 0.0012;
        points.rotation.x += 0.0006;
        renderer.render(scene, camera);
      }
      loop();
    })();
  </script>
</body>
</html>
"""

target_path = '/Users/ibraheembokhari/.gemini/antigravity/scratch/dunes-day/index.html'
with open(target_path, 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Successfully generated {target_path} ({len(html)} bytes)")
