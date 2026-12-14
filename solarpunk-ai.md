---
layout: solarpunk
title: SolarPunkAI
description: SolarPunkAI 的三项本地工程实践、开源模型榜单与核心宣言。
permalink: /solarpunk-ai/
---

<section class="solarpunk-hero">
  <div class="solarpunk-shell solarpunk-hero__inner">
    <div class="solarpunk-hero__copy">
      <div class="solarpunk-eyebrow">
        <span class="solarpunk-eyebrow__dot" aria-hidden="true"></span>
        <span>SOLARPUNK AI · OPEN FIELD PLATFORM</span>
      </div>
      <h1>太阳朋克 AI</h1>
      <div class="solarpunk-hero__definitions">
        <section class="solarpunk-def-card" aria-labelledby="what-is-solarpunk">
          <div class="solarpunk-def-card__head">
            <span class="solarpunk-def-card__index" aria-hidden="true">01</span>
            <h2 id="what-is-solarpunk">什么是太阳朋克</h2>
          </div>
          <p>一种面向未来的想象与实践：让技术修复生态、让能源服务社区，也让每个人都能参与建设可持续的生活。</p>
        </section>
        <section class="solarpunk-def-card" aria-labelledby="what-is-solarpunk-ai">
          <div class="solarpunk-def-card__head">
            <span class="solarpunk-def-card__index solarpunk-def-card__index--forest" aria-hidden="true">02</span>
            <h2 id="what-is-solarpunk-ai">什么是太阳朋克 AI</h2>
          </div>
          <p>把这套愿景落到人工智能：以开放、可控、可复用的工具增强人的创造力，而不是让人让渡判断与选择。</p>
        </section>
      </div>
      <div class="solarpunk-hero__actions">
        <a class="solarpunk-button" href="/benchmarks/">
          <span>查看开源模型榜单</span>
          <svg class="solarpunk-icon" viewBox="0 0 16 16" fill="none" aria-hidden="true">
            <path d="M4.5 11.5L11.5 4.5M11.5 4.5H5.75M11.5 4.5V10.25" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </a>
        <a class="solarpunk-text-link" href="#practices">
          <span>进入工程与实践</span>
          <svg class="solarpunk-icon" viewBox="0 0 16 16" fill="none" aria-hidden="true">
            <path d="M8 3.5V12.5M8 12.5L4.25 8.75M8 12.5L11.75 8.75" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </a>
      </div>
    </div>

    <figure class="solarpunk-greenhouse">
      <div class="solarpunk-greenhouse__plate" aria-hidden="true">
        <div class="solarpunk-greenhouse__plate-left">
          <span class="solarpunk-greenhouse__lights"><i></i><i></i><i></i></span>
          <span>SP-AI / BIO-COMPUTE CONSERVATORY</span>
        </div>
        <span class="solarpunk-greenhouse__status"><i></i> LOCAL SYMBIOSIS</span>
      </div>
      <div class="solarpunk-greenhouse__stage">
        <svg id="greenhouse-computer" viewBox="0 0 640 520" role="img" aria-labelledby="greenhouse-title greenhouse-description" xmlns="http://www.w3.org/2000/svg">
          <title id="greenhouse-title">太阳朋克生物计算温室节点：生态、光伏与本地算力共生</title>
          <desc id="greenhouse-description">一座精密玻璃拱顶温室中，集成光伏百叶顶棚与日光光束洒在中央模块化本地 AI 计算核心上，屏幕呈现植物叶序神经网络拓扑，周围环绕分层生态植被与能源总线。</desc>
          <defs>
            <!-- Sky & Atmospheric Sunlit Backdrop -->
            <radialGradient id="sp-sky-glow" cx="76%" cy="16%" r="72%" fx="78%" fy="14%">
              <stop offset="0%" stop-color="#FFE9B5" stop-opacity="0.92"/>
              <stop offset="32%" stop-color="#FAF0D4" stop-opacity="0.72"/>
              <stop offset="68%" stop-color="#F6F1E3" stop-opacity="0.95"/>
              <stop offset="100%" stop-color="#ECE6D5" stop-opacity="1"/>
            </radialGradient>
            <!-- Volumetric Sunbeam Shafts -->
            <linearGradient id="sp-sunbeam-1" x1="84%" y1="4%" x2="26%" y2="82%">
              <stop offset="0%" stop-color="#F59E0B" stop-opacity="0.22"/>
              <stop offset="48%" stop-color="#FBBF24" stop-opacity="0.09"/>
              <stop offset="100%" stop-color="#FBBF24" stop-opacity="0"/>
            </linearGradient>
            <linearGradient id="sp-sunbeam-2" x1="72%" y1="6%" x2="18%" y2="74%">
              <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.45"/>
              <stop offset="55%" stop-color="#FEF3C7" stop-opacity="0.14"/>
              <stop offset="100%" stop-color="#FEF3C7" stop-opacity="0"/>
            </linearGradient>
            <!-- Solar Halo -->
            <radialGradient id="sp-solar-orb" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stop-color="#FFFBEB"/>
              <stop offset="38%" stop-color="#FCD34D"/>
              <stop offset="72%" stop-color="#D97706" stop-opacity="0.48"/>
              <stop offset="100%" stop-color="#D97706" stop-opacity="0"/>
            </radialGradient>
            <!-- Conservatory Glass Gradient -->
            <linearGradient id="sp-glass-dome" x1="20%" y1="0%" x2="80%" y2="100%">
              <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.62"/>
              <stop offset="45%" stop-color="#E7F3EC" stop-opacity="0.26"/>
              <stop offset="100%" stop-color="#165B40" stop-opacity="0.08"/>
            </linearGradient>
            <!-- Photovoltaic Panel Gradient -->
            <linearGradient id="sp-pv-cell" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#1A3B2E"/>
              <stop offset="55%" stop-color="#102920"/>
              <stop offset="100%" stop-color="#0B1D17"/>
            </linearGradient>
            <!-- Architectural Pedestal & Floor -->
            <linearGradient id="sp-floor-disc" x1="50%" y1="0%" x2="50%" y2="100%">
              <stop offset="0%" stop-color="#E8DFC8"/>
              <stop offset="100%" stop-color="#D7CCB2"/>
            </linearGradient>
            <linearGradient id="sp-plinth-top" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#FCF9F0"/>
              <stop offset="100%" stop-color="#E9E0CA"/>
            </linearGradient>
            <linearGradient id="sp-plinth-front" x1="0%" y1="0%" x2="0%" y2="100%">
              <stop offset="0%" stop-color="#DDD2B8"/>
              <stop offset="100%" stop-color="#C9BCA0"/>
            </linearGradient>
            <!-- Hardware Chassis Materials -->
            <linearGradient id="sp-chassis-front" x1="0%" y1="0%" x2="0%" y2="100%">
              <stop offset="0%" stop-color="#FFFDF8"/>
              <stop offset="60%" stop-color="#F5EFE0"/>
              <stop offset="100%" stop-color="#E6DCC6"/>
            </linearGradient>
            <linearGradient id="sp-chassis-top" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#FFFFFF"/>
              <stop offset="100%" stop-color="#EDE4CE"/>
            </linearGradient>
            <linearGradient id="sp-chassis-side" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#225B43"/>
              <stop offset="100%" stop-color="#133829"/>
            </linearGradient>
            <linearGradient id="sp-brass" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#F6C86E"/>
              <stop offset="50%" stop-color="#D97706"/>
              <stop offset="100%" stop-color="#9A5004"/>
            </linearGradient>
            <!-- OLED Display Deep Emerald Surface -->
            <linearGradient id="sp-screen-bg" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#10251C"/>
              <stop offset="55%" stop-color="#0B1A14"/>
              <stop offset="100%" stop-color="#132B21"/>
            </linearGradient>
            <radialGradient id="sp-screen-glow" cx="44%" cy="48%" r="54%">
              <stop offset="0%" stop-color="#10B981" stop-opacity="0.28"/>
              <stop offset="55%" stop-color="#165B40" stop-opacity="0.12"/>
              <stop offset="100%" stop-color="#10B981" stop-opacity="0"/>
            </radialGradient>
            <!-- Botanical Leaf Gradients -->
            <linearGradient id="sp-leaf-deep" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#227553"/>
              <stop offset="100%" stop-color="#124732"/>
            </linearGradient>
            <linearGradient id="sp-leaf-mid" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#35956B"/>
              <stop offset="100%" stop-color="#1B6447"/>
            </linearGradient>
            <linearGradient id="sp-leaf-sunlit" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="#60B98E"/>
              <stop offset="100%" stop-color="#267956"/>
            </linearGradient>
            <linearGradient id="sp-planter" x1="0%" y1="0%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#ECE3CD"/>
              <stop offset="50%" stop-color="#FAF5E8"/>
              <stop offset="100%" stop-color="#D8CCB0"/>
            </linearGradient>
            <!-- Blueprint Fine Grid -->
            <pattern id="sp-arch-grid" width="24" height="24" patternUnits="userSpaceOnUse">
              <path d="M 24 0 L 0 0 0 24" fill="none" stroke="#165B40" stroke-opacity="0.065" stroke-width="0.75"/>
            </pattern>
            <!-- Subtle Soft Shadow Filter -->
            <filter id="sp-soft-shadow" x="-12%" y="-12%" width="124%" height="128%">
              <feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#14221B" flood-opacity="0.14"/>
            </filter>
            <filter id="sp-glow-signal" x="-30%" y="-30%" width="160%" height="160%">
              <feGaussianBlur stdDeviation="3" result="blur"/>
              <feMerge>
                <feMergeNode in="blur"/>
                <feMergeNode in="SourceGraphic"/>
              </feMerge>
            </filter>
            <!-- Clip for OLED Screen -->
            <clipPath id="sp-screen-clip">
              <rect x="202" y="218" width="184" height="126" rx="8"/>
            </clipPath>
            <!-- Clip for Conservatory Dome -->
            <clipPath id="sp-dome-clip">
              <path d="M 86 416 V 248 C 86 122, 186 58, 320 58 C 454 58, 554 122, 554 248 V 416 Z"/>
            </clipPath>
          </defs>

          <!-- Background Canvas -->
          <rect width="640" height="520" fill="url(#sp-sky-glow)"/>
          <rect width="640" height="520" fill="url(#sp-arch-grid)"/>

          <!-- Architectural Coordinate Calibration Marks -->
          <g class="sp-svg-meta" fill="#4A5B52" font-family="'SFMono-Regular', Consolas, monospace" font-size="9" opacity="0.62">
            <text x="24" y="28">ELEV. 01 · SOLAR DOME</text>
            <text x="536" y="28">37.4° N / OPT</text>
            <path d="M 24 40 H 44 M 24 40 V 58 M 616 40 H 596 M 616 40 V 58 M 24 492 H 44 M 24 492 V 474 M 616 492 H 596 M 616 492 V 474" fill="none" stroke="#165B40" stroke-opacity="0.28" stroke-width="1"/>
          </g>

          <!-- Atmospheric Solar Orb (Architectural Precision Halo, not cartoon rays) -->
          <g class="sp-svg-solar">
            <circle cx="514" cy="96" r="76" fill="url(#sp-solar-orb)" opacity="0.72"/>
            <circle cx="514" cy="96" r="38" fill="none" stroke="#D97706" stroke-opacity="0.24" stroke-width="1" stroke-dasharray="3 4"/>
            <circle cx="514" cy="96" r="24" fill="#FDE68A" opacity="0.9"/>
            <circle cx="514" cy="96" r="15" fill="#FFFBEB"/>
          </g>

          <!-- Conservatory Glass Dome Shell -->
          <g class="sp-svg-conservatory">
            <!-- Dome Glass Fill -->
            <path d="M 86 416 V 248 C 86 122, 186 58, 320 58 C 454 58, 554 122, 554 248 V 416 Z" fill="url(#sp-glass-dome)"/>

            <!-- Clipped Dome Interior: Sunbeams, Roof-Integrated PV Bays & Back Foliage -->
            <g clip-path="url(#sp-dome-clip)">
              <!-- Volumetric Diagonal Sunlight Shafts -->
              <polygon points="476,58 564,122 332,426 220,426" fill="url(#sp-sunbeam-1)"/>
              <polygon points="390,58 458,86 218,426 144,426" fill="url(#sp-sunbeam-2)"/>

              <!-- Architectural Roof-Integrated Photovoltaic Glass Bay (Upper Right Dome Segment) -->
              <g class="sp-svg-pv-array">
                <path d="M 332 62 C 424 66, 496 108, 530 182 L 474 188 C 446 128, 392 94, 326 88 Z" fill="url(#sp-pv-cell)" fill-opacity="0.88" stroke="#D97706" stroke-opacity="0.58" stroke-width="1.2"/>
                <!-- Precision Solar Cell Grid Lines Following Arch Curve -->
                <path d="M 330 75 C 414 80, 478 118, 508 184" fill="none" stroke="#10B981" stroke-opacity="0.34" stroke-width="0.9"/>
                <path d="M 378 68 L 368 96 M 422 82 L 406 112 M 462 104 L 440 136 M 496 136 L 466 164" fill="none" stroke="#10B981" stroke-opacity="0.38" stroke-width="0.9"/>
                <!-- Subtle Glass Specular Glint on Solar Bay -->
                <path d="M 342 66 C 412 72, 470 104, 504 162" fill="none" stroke="#FDE68A" stroke-opacity="0.36" stroke-width="1.4" stroke-linecap="round"/>
              </g>

              <!-- Back Botanical Silhouettes (Depth Layer inside Conservatory) -->
              <g opacity="0.16" fill="#165B40">
                <path d="M 112 414 C 108 338, 144 282, 198 258 C 178 308, 168 360, 174 414 Z"/>
                <path d="M 530 414 C 526 330, 490 278, 442 254 C 462 304, 470 356, 466 414 Z"/>
                <path d="M 212 414 C 210 364, 236 322, 266 304 C 252 342, 248 378, 250 414 Z"/>
              </g>
            </g>

            <!-- Architectural Curved Steel Ribs & Mullions -->
            <g fill="none" stroke="#165B40" stroke-linecap="round">
              <!-- Outer Structural Arch -->
              <path d="M 86 416 V 248 C 86 122, 186 58, 320 58 C 454 58, 554 122, 554 248 V 416" stroke-width="2.2" stroke-opacity="0.72"/>
              <!-- Secondary Inner Arch Frame -->
              <path d="M 96 416 V 249 C 96 130, 192 68, 320 68 C 448 68, 544 130, 544 249 V 416" stroke-width="1" stroke-opacity="0.30"/>
              <!-- Longitudinal Perspective Ribs -->
              <path d="M 164 416 V 246 C 164 148, 224 62, 320 58" stroke-width="1.3" stroke-opacity="0.40"/>
              <path d="M 476 416 V 246 C 476 148, 416 62, 320 58" stroke-width="1.3" stroke-opacity="0.40"/>
              <path d="M 244 416 V 244 C 244 158, 274 64, 320 58" stroke-width="1" stroke-opacity="0.20"/>
              <path d="M 396 416 V 244 C 396 158, 366 64, 320 58" stroke-width="1" stroke-opacity="0.20"/>
              <line x1="320" y1="58" x2="320" y2="178" stroke-width="1" stroke-opacity="0.20"/>
              <!-- Horizontal Transom Rings -->
              <path d="M 109 194 Q 320 166 531 194" stroke-width="1.2" stroke-opacity="0.34"/>
              <path d="M 86 274 Q 320 256 554 274" stroke-width="1.1" stroke-opacity="0.22"/>
              <path d="M 86 350 Q 320 340 554 350" stroke-width="1" stroke-opacity="0.16"/>
            </g>

            <!-- Crown Ventilator Cap -->
            <path d="M 294 60 C 294 49, 346 49, 346 60 Z" fill="#FDFBF4" stroke="#165B40" stroke-width="1.5"/>
            <line x1="320" y1="42" x2="320" y2="51" stroke="#165B40" stroke-width="1.5" stroke-linecap="round"/>
            <circle cx="320" cy="40" r="2.8" fill="#D97706"/>
          </g>

          <!-- Architectural Floor Stage & Elliptical Plinth -->
          <g class="sp-svg-stage">
            <ellipse cx="320" cy="442" rx="268" ry="34" fill="#14221B" opacity="0.06"/>
            <ellipse cx="320" cy="434" rx="252" ry="28" fill="url(#sp-floor-disc)" stroke="#165B40" stroke-opacity="0.22" stroke-width="1.2"/>
            <ellipse cx="320" cy="430" rx="236" ry="22" fill="none" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="1"/>
            <!-- Base Masonry Ring of Conservatory -->
            <path d="M 86 416 C 86 436, 190 450, 320 450 C 450 450, 554 436, 554 416" fill="none" stroke="#165B40" stroke-opacity="0.45" stroke-width="2"/>
          </g>

          <!-- Precision Energy & Telemetry Conduits (Solar Bus -> Local Compute Core -> Planters) -->
          <g class="sp-svg-conduits" fill="none" stroke-linecap="round" stroke-linejoin="round">
            <!-- Solar PV Roof Bus Running Cleanly Along Right Mullion to Compute Core -->
            <path d="M 476 188 V 226 Q 476 238 464 238 H 448" stroke="#D97706" stroke-width="2" stroke-opacity="0.78"/>
            <path d="M 476 188 V 226 Q 476 238 464 238 H 448" stroke="#FDE68A" stroke-width="1.1" stroke-dasharray="4 8" class="sp-svg-flow"/>
            <circle cx="476" cy="188" r="3.4" fill="#D97706"/>
            <!-- Left Hydroponic Sensor Conduit (Tucked Cleanly Below Canopy) -->
            <path d="M 164 382 H 176 Q 182 382 182 374 V 342" stroke="#10B981" stroke-width="1.7" stroke-opacity="0.72"/>
            <circle cx="164" cy="382" r="2.8" fill="#10B981"/>
            <!-- Right Hydroponic Sensor Conduit -->
            <path d="M 476 382 H 464 Q 458 382 458 374 V 342" stroke="#D97706" stroke-width="1.7" stroke-opacity="0.68"/>
            <circle cx="476" cy="382" r="2.8" fill="#D97706"/>
          </g>

          <!-- Left Architectural Botanical Cluster (Sculpted Split-Leaf Monstera & Ferns) -->
          <g class="sp-svg-botanical-left">
            <!-- Slender Arching Fern Frond -->
            <path d="M 138 362 C 122 316, 126 266, 152 228" fill="none" stroke="#165B40" stroke-width="1.5" stroke-linecap="round"/>
            <g fill="url(#sp-leaf-mid)" opacity="0.88">
              <ellipse cx="132" cy="272" rx="11" ry="4.2" transform="rotate(-24 132 272)"/>
              <ellipse cx="147" cy="264" rx="11" ry="4.2" transform="rotate(28 147 264)"/>
              <ellipse cx="139" cy="248" rx="9.5" ry="3.8" transform="rotate(-22 139 248)"/>
              <ellipse cx="152" cy="242" rx="9" ry="3.6" transform="rotate(30 152 242)"/>
              <ellipse cx="152" cy="226" rx="5.5" ry="8" transform="rotate(14 152 226)"/>
            </g>
            <!-- Sculpted Monstera Broad Leaf (Left) -->
            <path d="M 128 364 C 92 344, 72 302, 86 268 C 102 270, 110 278, 114 286 C 112 274, 116 266, 126 266 C 142 284, 146 322, 138 364 Z" fill="url(#sp-leaf-deep)"/>
            <path d="M 96 276 C 110 304, 122 332, 132 362" fill="none" stroke="#6EE7B7" stroke-opacity="0.42" stroke-width="1.1"/>
            <!-- Sunlit Secondary Leaf Reaching Toward Compute Core -->
            <path d="M 144 364 C 150 322, 168 286, 198 272 C 194 310, 176 344, 152 366 Z" fill="url(#sp-leaf-mid)"/>
            <path d="M 196 274 C 178 304, 164 334, 150 362" fill="none" stroke="#A7F3D0" stroke-opacity="0.45" stroke-width="1"/>
            <!-- Sunlit Foreground Leaf -->
            <path d="M 124 370 C 86 362, 62 332, 70 298 C 98 300, 122 324, 132 368 Z" fill="url(#sp-leaf-sunlit)"/>
            <path d="M 72 300 C 96 320, 112 342, 128 366" fill="none" stroke="#ECFDF5" stroke-opacity="0.52" stroke-width="1"/>
            <!-- Architectural Fluted Ceramic Planter -->
            <ellipse cx="136" cy="426" rx="38" ry="6" fill="#14221B" opacity="0.10"/>
            <path d="M 96 364 H 176 L 168 422 C 167 427, 105 427, 104 422 Z" fill="url(#sp-planter)" stroke="#165B40" stroke-opacity="0.34" stroke-width="1.2"/>
            <ellipse cx="136" cy="364" rx="40" ry="7.5" fill="#233C30" stroke="#165B40" stroke-opacity="0.38" stroke-width="1.1"/>
            <path d="M 113 374 V 418 M 129 376 V 420 M 145 376 V 420 M 160 374 V 418" stroke="#165B40" stroke-opacity="0.14" stroke-width="1"/>
          </g>

          <!-- Right Architectural Botanical Cluster -->
          <g class="sp-svg-botanical-right">
            <!-- Slender Arching Fern Frond -->
            <path d="M 502 362 C 516 318, 514 270, 490 234" fill="none" stroke="#165B40" stroke-width="1.5" stroke-linecap="round"/>
            <g fill="url(#sp-leaf-mid)" opacity="0.88">
              <ellipse cx="508" cy="276" rx="11" ry="4.2" transform="rotate(24 508 276)"/>
              <ellipse cx="494" cy="268" rx="11" ry="4.2" transform="rotate(-28 494 268)"/>
              <ellipse cx="502" cy="252" rx="9.5" ry="3.8" transform="rotate(22 502 252)"/>
              <ellipse cx="490" cy="246" rx="9" ry="3.6" transform="rotate(-30 490 246)"/>
              <ellipse cx="489" cy="232" rx="5.5" ry="8" transform="rotate(-14 489 232)"/>
            </g>
            <!-- Sculpted Monstera Broad Leaf (Right) -->
            <path d="M 512 364 C 548 344, 566 302, 552 268 C 536 270, 528 278, 524 286 C 526 274, 522 266, 512 266 C 496 284, 492 322, 500 364 Z" fill="url(#sp-leaf-deep)"/>
            <path d="M 542 276 C 528 304, 516 332, 506 362" fill="none" stroke="#6EE7B7" stroke-opacity="0.42" stroke-width="1.1"/>
            <!-- Secondary Inner Leaf -->
            <path d="M 496 364 C 488 322, 470 288, 444 274 C 448 312, 464 344, 488 366 Z" fill="url(#sp-leaf-mid)"/>
            <path d="M 446 276 C 464 306, 476 334, 490 362" fill="none" stroke="#A7F3D0" stroke-opacity="0.45" stroke-width="1"/>
            <!-- Sunlit Foreground Leaf -->
            <path d="M 516 370 C 554 362, 578 332, 570 298 C 542 300, 518 324, 508 368 Z" fill="url(#sp-leaf-sunlit)"/>
            <path d="M 568 300 C 544 320, 528 342, 512 366" fill="none" stroke="#ECFDF5" stroke-opacity="0.52" stroke-width="1"/>
            <!-- Architectural Fluted Ceramic Planter -->
            <ellipse cx="504" cy="426" rx="38" ry="6" fill="#14221B" opacity="0.10"/>
            <path d="M 464 364 H 544 L 536 422 C 535 427, 473 427, 472 422 Z" fill="url(#sp-planter)" stroke="#165B40" stroke-opacity="0.34" stroke-width="1.2"/>
            <ellipse cx="504" cy="364" rx="40" ry="7.5" fill="#233C30" stroke="#165B40" stroke-opacity="0.38" stroke-width="1.1"/>
            <path d="M 481 374 V 418 M 497 376 V 420 M 513 376 V 420 M 528 374 V 418" stroke="#165B40" stroke-opacity="0.14" stroke-width="1"/>
          </g>

          <!-- Centerpiece: Modular Local AI Bio-Compute Workstation (Dieter Rams × SolarPunk Precision) -->
          <g class="sp-svg-workstation" filter="url(#sp-soft-shadow)">
            <!-- Architectural Desk / Plinth Base -->
            <path d="M 164 410 L 182 396 H 458 L 476 410 Z" fill="url(#sp-plinth-top)" stroke="#14221B" stroke-opacity="0.18" stroke-width="1"/>
            <rect x="164" y="410" width="312" height="18" rx="3" fill="url(#sp-plinth-front)" stroke="#14221B" stroke-opacity="0.18" stroke-width="1"/>
            <!-- Subtle Brass Trim Strip on Desk Edge -->
            <line x1="176" y1="418" x2="464" y2="418" stroke="#D97706" stroke-opacity="0.45" stroke-width="1.2"/>

            <!-- Main Compute Unit Enclosure (2.5D Isometric Precision Chassis) -->
            <!-- Top Beveled Lid -->
            <path d="M 196 198 L 214 182 H 442 L 456 198 Z" fill="url(#sp-chassis-top)" stroke="#14221B" stroke-opacity="0.22" stroke-width="1.2"/>
            <!-- Top Solar Heat-Sink Louvers -->
            <g stroke="#165B40" stroke-opacity="0.28" stroke-width="1.3" stroke-linecap="round">
              <line x1="234" y1="189" x2="318" y2="189"/>
              <line x1="229" y1="193" x2="313" y2="193"/>
              <line x1="342" y1="189" x2="424" y2="189"/>
              <line x1="337" y1="193" x2="419" y2="193"/>
            </g>

            <!-- Right Anodized Forest-Emerald Side Cheek -->
            <path d="M 442 198 L 456 198 V 366 L 442 378 Z" fill="url(#sp-chassis-side)"/>

            <!-- Front Precision Ceramic-Ivory Faceplate -->
            <rect x="184" y="198" width="258" height="180" rx="12" fill="url(#sp-chassis-front)" stroke="#14221B" stroke-opacity="0.24" stroke-width="1.4"/>
            <!-- Crisp Inner Specular Bezel -->
            <rect x="186" y="200" width="254" height="176" rx="10" fill="none" stroke="#FFFFFF" stroke-opacity="0.72" stroke-width="1"/>

            <!-- Recessed Obsidian-Emerald OLED Display Housing -->
            <rect x="198" y="214" width="192" height="134" rx="10" fill="#14221B"/>
            <rect x="202" y="218" width="184" height="126" rx="8" fill="url(#sp-screen-bg)"/>
            <rect x="202" y="218" width="184" height="126" rx="8" fill="url(#sp-screen-glow)"/>

            <!-- Screen Interior: Botanical Neural-Topology & Local Telemetry UI -->
            <g clip-path="url(#sp-screen-clip)">
              <!-- Fine OLED Coordinate Grid -->
              <g stroke="#10B981" stroke-opacity="0.11" stroke-width="0.6">
                <line x1="202" y1="242" x2="386" y2="242"/>
                <line x1="202" y1="266" x2="386" y2="266"/>
                <line x1="202" y1="290" x2="386" y2="290"/>
                <line x1="202" y1="314" x2="386" y2="314"/>
                <line x1="238" y1="218" x2="238" y2="344"/>
                <line x1="274" y1="218" x2="274" y2="344"/>
                <line x1="310" y1="218" x2="310" y2="344"/>
                <line x1="346" y1="218" x2="346" y2="344"/>
              </g>

              <!-- Top Micro Status Header on Display -->
              <text x="212" y="232" fill="#86EFAC" font-family="'SFMono-Regular', Consolas, monospace" font-size="7.5" letter-spacing="0.08em">LOCAL NODE · 100% PRIVATE</text>
              <circle cx="372" cy="229" r="2.6" fill="#10B981" class="sp-svg-pulse"/>

              <!-- Phyllotaxis Botanical Neural Graph (Symbiosis Core Emblem) -->
              <g transform="translate(274, 282)">
                <!-- Concentric Orbital Calibration Rings -->
                <circle cx="0" cy="0" r="38" fill="none" stroke="#10B981" stroke-opacity="0.24" stroke-width="0.9" stroke-dasharray="2 3"/>
                <circle cx="0" cy="0" r="24" fill="none" stroke="#10B981" stroke-opacity="0.38" stroke-width="1"/>
                <!-- Neural Circuit Connections -->
                <g stroke="#34D399" stroke-opacity="0.58" stroke-width="1.1">
                  <line x1="0" y1="28" x2="0" y2="-28"/>
                  <line x1="0" y1="4" x2="-26" y2="-16"/>
                  <line x1="0" y1="4" x2="26" y2="-16"/>
                  <line x1="0" y1="-10" x2="-18" y2="-26"/>
                  <line x1="0" y1="-10" x2="18" y2="-26"/>
                </g>
                <!-- Glowing Geometric Botanical Leaves -->
                <path d="M 0 12 C -20 10, -32 -2, -30 -20 C -12 -18, 0 -6, 0 12 Z" fill="#10B981" fill-opacity="0.28" stroke="#34D399" stroke-width="1.35"/>
                <path d="M 0 2 C 20 0, 32 -12, 30 -30 C 12 -28, 0 -16, 0 2 Z" fill="#10B981" fill-opacity="0.34" stroke="#6EE7B7" stroke-width="1.35"/>
                <!-- Synaptic Nodes -->
                <circle cx="0" cy="12" r="3" fill="#FBBF24" filter="url(#sp-glow-signal)"/>
                <circle cx="-30" cy="-20" r="2.5" fill="#6EE7B7"/>
                <circle cx="30" cy="-30" r="2.5" fill="#6EE7B7"/>
                <circle cx="0" cy="-28" r="2.5" fill="#FCD34D"/>
                <circle cx="0" cy="28" r="2.2" fill="#10B981"/>
              </g>

              <!-- Right Telemetry Column inside Screen -->
              <g font-family="'SFMono-Regular', Consolas, monospace">
                <text x="330" y="254" fill="#94B5A5" font-size="6.8">SOLAR IN</text>
                <rect x="330" y="259" width="46" height="4" rx="2" fill="#1B3B2E"/>
                <rect x="330" y="259" width="38" height="4" rx="2" fill="#F59E0B"/>

                <text x="330" y="276" fill="#94B5A5" font-size="6.8">NPU LOAD</text>
                <rect x="330" y="281" width="46" height="4" rx="2" fill="#1B3B2E"/>
                <rect x="330" y="281" width="31" height="4" rx="2" fill="#10B981"/>

                <text x="330" y="298" fill="#94B5A5" font-size="6.8">MEM FREE</text>
                <rect x="330" y="303" width="46" height="4" rx="2" fill="#1B3B2E"/>
                <rect x="330" y="303" width="41" height="4" rx="2" fill="#34D399"/>
              </g>

              <!-- Live Signal Waveform Footer on Display -->
              <path d="M 212 330 Q 224 322, 236 330 T 260 328 T 284 322 T 308 331 T 332 325 T 356 329 T 376 324" fill="none" stroke="#10B981" stroke-width="1.35" stroke-opacity="0.82"/>
              <!-- Subtle Diagonal Glass Screen Reflection -->
              <polygon points="202,218 286,218 228,344 202,344" fill="#FFFFFF" opacity="0.045"/>
            </g>

            <!-- Right Precision Hardware Control Module -->
            <g class="sp-svg-controls">
              <!-- Machined Brass Rotary Encoder Dial -->
              <circle cx="416" cy="242" r="15" fill="#DDD3BC" stroke="#14221B" stroke-opacity="0.22" stroke-width="1"/>
              <circle cx="416" cy="242" r="11.5" fill="url(#sp-brass)"/>
              <circle cx="416" cy="242" r="8" fill="#FDFBF4" fill-opacity="0.16"/>
              <line x1="416" y1="242" x2="422" y2="235" stroke="#14221B" stroke-width="1.8" stroke-linecap="round"/>

              <!-- Secondary Precision Toggle Dial -->
              <circle cx="416" cy="282" r="10.5" fill="#165B40" stroke="#14221B" stroke-opacity="0.26" stroke-width="1"/>
              <circle cx="416" cy="282" r="5" fill="#10B981" fill-opacity="0.35"/>
              <circle cx="416" cy="282" r="2.2" fill="#E5F5EC"/>

              <!-- Precision LED Matrix Strip -->
              <rect x="404" y="306" width="24" height="3.5" rx="1.75" fill="#10B981"/>
              <rect x="404" y="314" width="18" height="3.5" rx="1.75" fill="#D97706"/>
              <rect x="404" y="322" width="24" height="3.5" rx="1.75" fill="#C7BCA4"/>
              <rect x="404" y="330" width="14" height="3.5" rx="1.75" fill="#C7BCA4"/>
            </g>

            <!-- Lower Chassis Intake Grilles & Modular Drive Slot -->
            <rect x="200" y="357" width="84" height="10" rx="3" fill="#14221B" fill-opacity="0.82"/>
            <rect x="205" y="361" width="52" height="2" rx="1" fill="#10B981" opacity="0.65"/>
            <g stroke="#14221B" stroke-opacity="0.28" stroke-width="1.5" stroke-linecap="round">
              <line x1="306" y1="358" x2="306" y2="366"/>
              <line x1="314" y1="358" x2="314" y2="366"/>
              <line x1="322" y1="358" x2="322" y2="366"/>
              <line x1="330" y1="358" x2="330" y2="366"/>
              <line x1="338" y1="358" x2="338" y2="366"/>
              <line x1="346" y1="358" x2="346" y2="366"/>
              <line x1="354" y1="358" x2="354" y2="366"/>
            </g>
            <text x="372" y="365" fill="#4A5B52" font-family="'SFMono-Regular', Consolas, monospace" font-size="8" font-weight="700" letter-spacing="0.08em">SP-01</text>

            <!-- Compact Low-Profile Mechanical Input Deck -->
            <path d="M 218 394 L 228 383 H 408 L 418 394 Z" fill="#FDFBF4" stroke="#14221B" stroke-opacity="0.22" stroke-width="1.1"/>
            <path d="M 218 394 H 418 V 399 C 418 401, 416 402, 414 402 H 222 C 220 402, 218 401, 218 399 Z" fill="#DDD2B8" stroke="#14221B" stroke-opacity="0.2" stroke-width="1"/>
            <!-- Keycap Rows -->
            <g fill="#E9E0CA" stroke="#14221B" stroke-opacity="0.16" stroke-width="0.7">
              <rect x="234" y="386" width="22" height="4" rx="1"/>
              <rect x="260" y="386" width="22" height="4" rx="1"/>
              <rect x="286" y="386" width="22" height="4" rx="1"/>
              <rect x="312" y="386" width="22" height="4" rx="1"/>
              <rect x="338" y="386" width="22" height="4" rx="1"/>
              <rect x="364" y="386" width="24" height="4" rx="1" fill="#D97706" fill-opacity="0.55"/>
              <rect x="252" y="391" width="128" height="3" rx="1" fill="#165B40" fill-opacity="0.22"/>
            </g>
          </g>

          <!-- Floating Precision Telemetry Callout Chip (Top Left with Architectural Leader Line) -->
          <g class="sp-svg-callout">
            <path d="M 182 114 H 204 L 222 182" fill="none" stroke="#165B40" stroke-opacity="0.32" stroke-width="1" stroke-dasharray="2 3"/>
            <circle cx="222" cy="182" r="2.4" fill="#10B981"/>
            <rect x="34" y="90" width="148" height="46" rx="10" fill="#FDFBF4" fill-opacity="0.94" stroke="#165B40" stroke-opacity="0.18" stroke-width="1"/>
            <circle cx="52" cy="113" r="5" fill="#10B981" fill-opacity="0.22"/>
            <circle cx="52" cy="113" r="2.6" fill="#10B981"/>
            <text x="66" y="109" fill="#14221B" font-family="'SFMono-Regular', Consolas, monospace" font-size="9.5" font-weight="700">EDGE INFERENCE</text>
            <text x="66" y="123" fill="#4A5B52" font-family="'SFMono-Regular', Consolas, monospace" font-size="8.5">LOCAL · ZERO LOCK-IN</text>
          </g>

          <!-- Floating Solar Efficiency Chip (Cleanly Seated Below Stage Right) -->
          <g class="sp-svg-callout">
            <rect x="444" y="460" width="162" height="40" rx="10" fill="#13211A" fill-opacity="0.94" stroke="#10B981" stroke-opacity="0.28" stroke-width="1"/>
            <circle cx="462" cy="480" r="3" fill="#F59E0B"/>
            <text x="474" y="477" fill="#E5F5EC" font-family="'SFMono-Regular', Consolas, monospace" font-size="8.5" font-weight="700">OPEN WEIGHTS</text>
            <text x="474" y="489" fill="#86EFAC" font-family="'SFMono-Regular', Consolas, monospace" font-size="8">VERIFIABLE STACK</text>
          </g>
        </svg>
      </div>
      <figcaption>
        <span>BIO-COMPUTE / 01</span>
        <span>太阳朋克温室计算节点 · 生态与本地算力共生</span>
      </figcaption>
    </figure>
  </div>
</section>

<section class="solarpunk-section solarpunk-shell" id="manifesto">
  <div class="solarpunk-section__header solarpunk-section__header--row">
    <div>
      <p class="solarpunk-eyebrow">CORE PRINCIPLES · 03</p>
      <h2>核心主张</h2>
    </div>
    <p>技术是工具，人才是目的。三项原则约束每一次选择，也检验每一个公开实践。</p>
  </div>
  <ol class="solarpunk-principles__list">
    <li>
      <div class="solarpunk-principles__head">
        <span class="solarpunk-principles__index">01</span>
        <span class="solarpunk-principles__icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none">
            <circle cx="12" cy="8" r="3.5" stroke="currentColor" stroke-width="1.6"/>
            <path d="M5.5 19.5C6.5 15.8 9 14 12 14C15 14 17.5 15.8 18.5 19.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>
            <circle cx="12" cy="12" r="9.5" stroke="currentColor" stroke-width="1.2" stroke-opacity="0.28"/>
          </svg>
        </span>
      </div>
      <div class="solarpunk-principles__reading" role="img" aria-label="状态：以人为本"><i></i> AI FOR HUMAN</div>
      <h3>AI 以人为本</h3>
      <p>AI 应当扩展人的能力、尊严与创造空间，而不是用自动化替代人的主体性。</p>
    </li>
    <li>
      <div class="solarpunk-principles__head">
        <span class="solarpunk-principles__index">02</span>
        <span class="solarpunk-principles__icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none">
            <path d="M12 3.5L19 6.5V12.2C19 16.4 16 19.4 12 20.8C8 19.4 5 16.4 5 12.2V6.5L12 3.5Z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>
            <path d="M9.5 12.2L11.2 13.9L14.8 10.3" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </span>
      </div>
      <div class="solarpunk-principles__reading" role="img" aria-label="状态：数字自决"><i></i> DIGITAL SELF-DETERMINATION</div>
      <h3>数字自决权</h3>
      <p>个人能够掌握数据、选择工具、理解系统，并随时迁移或退出，而不被平台锁定。</p>
    </li>
    <li>
      <div class="solarpunk-principles__head">
        <span class="solarpunk-principles__index">03</span>
        <span class="solarpunk-principles__icon" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none">
            <path d="M12 4.5L20 8.5L12 12.5L4 8.5L12 4.5Z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>
            <path d="M4 12.5L12 16.5L20 12.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
            <path d="M4 16.5L12 20.5L20 16.5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" stroke-opacity="0.6"/>
          </svg>
        </span>
      </div>
      <div class="solarpunk-principles__reading" role="img" aria-label="状态：分层智能"><i></i> LAYERED INTELLIGENCE</div>
      <h3>分层智能</h3>
      <p>让本地小模型、个人知识库与云端能力各就其位，在成本、隐私与能力之间保持清醒取舍。</p>
    </li>
  </ol>
</section>

{% include benchmark-preview.html %}

<section class="solarpunk-section solarpunk-section--tinted" id="practices">
  <div class="solarpunk-shell">
    <div class="solarpunk-section__header solarpunk-section__header--row">
      <div>
        <p class="solarpunk-eyebrow">ENGINEERING &amp; PRACTICE · OPEN DOCS</p>
        <h2>工程与实践</h2>
      </div>
      <p>围绕个人本地 AI、开源组件与可复用工程，把抽象主张变成可以检查、运行和接续的实践。</p>
    </div>
    <div class="solarpunk-practice-grid">
      {% assign sorted_documents = site.solarpunk | sort: "order" %}
      {% for document in sorted_documents %}
      <article class="solarpunk-practice-card">
        <div class="solarpunk-practice-card__topline">
          <span class="solarpunk-practice-card__cat">{{ document.category }}</span>
          <span class="solarpunk-practice-card__num" aria-hidden="true">0{{ forloop.index }}</span>
        </div>
        <div class="solarpunk-practice-card__badges">
          <span class="solarpunk-practice-card__status">{{ document.status }}</span>
          <span class="solarpunk-practice-card__pillar">{{ document.pillar }}</span>
        </div>
        <h3><a href="{{ document.url | relative_url }}">{{ document.title }} <span class="solarpunk-practice-card__arrow" aria-hidden="true">→</span></a></h3>
        <p class="solarpunk-practice-card__summary">{{ document.summary }}</p>
        <ul class="solarpunk-practice-card__highlights" aria-label="实践要点">
          {% for highlight in document.highlights %}
          <li>{{ highlight }}</li>
          {% endfor %}
        </ul>
        <div class="solarpunk-practice-card__actions">
          <a class="solarpunk-practice-card__benchmark" href="{{ '/benchmarks/' | relative_url }}#{{ document.benchmark_tab }}">
            <span>对应子榜</span>
            <strong>
              {% case document.benchmark_tab %}
              {% when "llm" %}通用与端侧大模型
              {% when "embedding" %}向量嵌入
              {% when "ocr" %}文档解析与 OCR
              {% endcase %}
              <span aria-hidden="true">↗</span>
            </strong>
          </a>
        </div>
      </article>
      {% endfor %}
    </div>
  </div>
</section>
