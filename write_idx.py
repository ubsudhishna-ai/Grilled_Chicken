with open(r"c:\Projects\Grilled_Chicken\index.html", "w", encoding="utf-8") as f:
    f.write("""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="The Ultimate Grilled Chicken - Interactive recipe builder with customizable cuts, methods, flavors, and cook mode">
  <title>The Ultimate Grilled Chicken | Interactive Recipe Builder</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="styles.css">
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🍗</text></svg>">
</head>
<body>
  <a href="#main-content" class="skip-link">Skip to main content</a>
  
  <div class="bg-animation" aria-hidden="true">
    <div class="bg-orb orb-1"></div>
    <div class="bg-orb orb-2"></div>
    <div class="bg-orb orb-3"></div>
    <div class="bg-grid"></div>
  </div>

  <dialog id="builderModal" class="builder-modal" role="dialog" aria-labelledby="builder-title" aria-modal="true">
    <div class="modal-content builder-content">
      <header class="builder-header">
        <div class="builder-logo" aria-hidden="true">🍗</div>
        <h2 id="builder-title">Build Your Perfect Chicken</h2>
        <p class="builder-subtitle">5 quick steps • Fully customized • Ready to grill</p>
      </header>
      
      <form id="recipeBuilderForm" class="builder-form">
        <fieldset class="builder-step active" data-step="1">
          <legend class="step-legend"><span class="step-number">1</span><span class="step-title-text">Choose Your Cut</span></legend>
          <div class="option-grid" role="radiogroup" aria-label="Chicken cut">
            <label class="option-card" data-value="breast"><input type="radio" name="cut" value="breast" checked><div class="option-visual"><span class="option-emoji">🍗</span><div class="option-glow"></div></div><div class="option-info"><h4>Boneless Breast</h4><p>Lean, quick-cooking, versatile</p></div><div class="option-meta"><span class="meta-tag">10-12 min</span><span class="meta-tag">Low fat</span></div><div class="option-check" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg></div></label>
            <label class="option-card" data-value="thigh"><input type="radio" name="cut" value="thigh"><div class="option-visual"><span class="option-emoji">🍗</span><div class="option-glow"></div></div><div class="option-info"><h4>Bone-in Thigh</h4><p>Juicy, forgiving, more flavor</p></div><div class="option-meta"><span class="meta-tag">25-30 min</span><span class="meta-tag">Higher fat</span></div><div class="option-check" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg></div></label>
            <label class="option-card" data-value="drumstick"><input type="radio" name="cut" value="drumstick"><div class="option-visual"><span class="option-emoji">🍖</span><div class="option-glow"></div></div><div class="option-info"><h4>Drumsticks</h4><p>Fun to eat, great for crowds</p></div><div class="option-meta"><span class="meta-tag">25-30 min</span><span class="meta-tag">Bone-in</span></div><div class="option-check" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg></div></label>
            <label class="option-card" data-value="wing"><input type="radio" name="cut" value="wing"><div class="option-visual"><span class="option-emoji">🍗</span><div class="option-glow"></div></div><div class="option-info"><h4>Wings</h4><p>Party favorite, crispy skin</p></div><div class="option-meta"><span class="meta-tag">20-25 min</span><span class="meta-tag">High skin</span></div><div class="option-check" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg></div></label>
            <label class="option-card" data-value="whole"><input type="radio" name="cut" value="whole"><div class="option-visual"><span class="option-emoji">🐔</span><div class="option-glow"></div></div><div class="option-info"><h4>Whole Chicken</h4><p>Impressive, feeds a crowd</p></div><div class="option-meta"><span class="meta-tag">60-90 min</span><span class="meta-tag">Spatchcock</span></div><div class="option-check" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg></div></label>
            <label class="option-card" data-value="tender"><input type="radio" name="cut" value="tender"><div class="option-visual"><span class="option-emoji">🍗</span><div class="option-glow"></div></div><div class="option-info"><h4>Tenders/Strips</h4><p>Ultra-fast, kid-friendly</p></div><div class="option-meta"><span class="meta-tag">6-8 min</span><span class="meta-tag">Very lean</span></div><div class="option-check" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg></div></label>
          </div>
        </fieldset>
""")