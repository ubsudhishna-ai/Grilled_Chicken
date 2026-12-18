import base64

def p1():
    return """// Grilled Chicken Guide - Complete Implementation
(function() {
  'use strict';

  const BASE_SERVINGS = 4;
  const ingredientsData = {
    marinade: [
      { id: 'm1', name: 'Olive oil', baseAmount: 60, unit: 'ml', note: '~ ¼ cup' },
      { id: 'm2', name: 'Lemon juice', baseAmount: 30, unit: 'ml', note: '~ 2 tbsp (fresh)' },
      { id: 'm3', name: 'Soy sauce', baseAmount: 30, unit: 'ml', note: '~ 2 tbsp (low sodium)' },
      { id: 'm4', name: 'Garlic', baseAmount: 4, unit: 'cloves', note: 'minced' },
      { id: 'm5', name: 'Fresh rosemary', baseAmount: 2, unit: 'tbsp', note: 'chopped' },
      { id: 'm6', name: 'Fresh thyme', baseAmount: 1, unit: 'tbsp', note: 'leaves only' },
      { id: 'm7', name: 'Honey', baseAmount: 15, unit: 'ml', note: '~1 tbsp' },
      { id: 'm8', name: 'Black pepper', baseAmount: 1, unit: 'tsp', note: 'freshly cracked' }
    ],
    dryRub: [
      { id: 'r1', name: 'Kosher salt', baseAmount: 2, unit: 'tbsp' },
      { id: 'r2', name: 'Smoked paprika', baseAmount: 2, unit: 'tbsp' },
      { id: 'r3', name: 'Garlic powder', baseAmount: 1, unit: 'tbsp' },
      { id: 'r4', name: 'Onion powder', baseAmount: 1, unit: 'tbsp' },
      { id: 'r5', name: 'Black pepper', baseAmount: 1, unit: 'tbsp', note: 'freshly cracked' },
      { id: 'r6', name: 'Dried oregano', baseAmount: 1, unit: 'tsp' },
      { id: 'r7', name: 'Cayenne pepper', baseAmount: 0.5, unit: 'tsp', note: 'adjust to heat preference' },
      { id: 'r8', name: 'Brown sugar', baseAmount: 1, unit: 'tbsp', note: 'packed' }
    ],
    chicken: [
      { id: 'c1', name: 'Chicken breasts (boneless, skinless)', baseAmount: 4, unit: 'pieces', note: '~170g each, pounded to ¾" thickness' },
      { id: 'c2', name: 'Chicken thigh (bone-in, skin-on)', baseAmount: 4, unit: 'pieces', note: '~200g each, alternative option' }
    ]
  };

  const stepsData = [
    { id: 's1', title: 'Prepare Marinade', description: 'Whisk all marinade ingredients in a bowl until well combined. Reserve ¼ cup for basting later.', timer: { label: 'Mix: 2 min', seconds: 120 }, tips: ['Use a zip-top bag for easy coating', "Don't skip the reserved basting portion"] },
    { id: 's2', title: 'Marinate Chicken', description: 'Place chicken in marinade, ensuring all pieces are coated. Refrigerate.', timer: { label: 'Marinate: 30 min', seconds: 1800 }, tips: ['2 hours max for breasts (acid toughens)', 'Overnight OK for thighs'] },
    { id: 's3', title: 'Prepare Dry Rub', description: 'Mix all dry rub ingredients in a small bowl. Pat chicken dry with paper towels, then coat evenly with rub.', timer: { label: 'Rub & Rest: 10 min', seconds: 600 }, tips: ['Press rub into meat for adhesion', 'Let sit at room temp while grill heats'] },
    { id: 's4', title: 'Preheat Grill (Two-zone)', description: 'Set up grill for two-zone cooking: direct heat ~450-500°F, indirect heat ~350-375°F. Clean and oil grates.', timer: { label: 'Preheat: 15 min', seconds: 900 }, tips: ['Oil grates with paper towel + tongs', 'Gas: high/med-low zones. Charcoal: coals on one side'] },
    { id: 's5', title: 'Sear Chicken (Direct Heat)', description: 'Place chicken on direct heat. Sear 2-3 min/side until grill marks form and release easily. Move to indirect if flare-ups.', timer: { label: 'Sear: 4-6 min', seconds: 300 }, tips: ["Don't move too early — wait for release", 'Spray bottle ready for flare-ups'] },
    { id: 's6', title: 'Finish on Indirect Heat', description: 'Move chicken to indirect zone. Close lid. Cook until internal temp reaches 160°F (breast) / 175°F (thigh).', timer: { label: 'Finish: 15-20 min', seconds: 1200 }, tips: ['Pull breast at 160°F — carryover to 165°F', 'Thighs can go to 175°F for tenderness'] },
    { id: 's7', title: 'Rest & Serve', description: 'Transfer to cutting board. Tent loosely with foil. Rest 5-10 min. Slice against grain. Baste with reserved marinade.', timer: { label: 'Rest: 5-10 min', seconds: 300 }, tips: ['Rest is non-negotiable for juicy meat', 'Slice breast diagonally for tenderness'] }
  ];

  let currentServings = BASE_SERVINGS;
  let completedIngredients = new Set();
  let completedSteps = new Set();
  let activeTimers = new Map();

  const servingsSelect = document.getElementById('servingsSelect');
  const servingsDisplay = document.getElementById('servingsDisplay');
  const cookModeToggle = document.getElementById('cookModeToggle');
  const resetDataLink = document.getElementById('resetData');
  const timerModal = document.getElementById('timerModal');
  const modalMessage = document.getElementById('modal-message');
  const modalClose = document.getElementById('modalClose');
"""

def p2():
    return """
  function init() {
    loadProgress();
    renderIngredients();
    renderSteps();
    updateServingsDisplay();
    setupEventListeners();
    applyCookMode();
    initBuilder();
  }

  function loadProgress() {
    try {
      const saved = JSON.parse(localStorage.getItem('grilledChickenProgress') || '{}');
      currentServings = saved.servings || BASE_SERVINGS;
      completedIngredients = new Set(saved.completedIngredients || []);
      completedSteps = new Set(saved.completedSteps || []);
      if (servingsSelect) servingsSelect.value = String(currentServings);
    } catch (e) {
      console.warn('Failed to load progress:', e);
    }
  }

  function saveProgress() {
    try {
      localStorage.setItem('grilledChickenProgress', JSON.stringify({
        servings: currentServings,
        completedIngredients: Array.from(completedIngredients),
        completedSteps: Array.from(completedSteps)
      }));
    } catch (e) {
      console.warn('Failed to save progress:', e);
    }
  }

  function resetProgress() {
    completedIngredients.clear();
    completedSteps.clear();
    currentServings = BASE_SERVINGS;
    if (servingsSelect) servingsSelect.value = String(BASE_SERVINGS);
    saveProgress();
    renderIngredients();
    renderSteps();
    updateServingsDisplay();
    applyCookMode();
  }

  function getScaleFactor() {
    return currentServings / BASE_SERVINGS;
  }

  function formatAmount(amount, unit) {
    const scale = getScaleFactor();
    const scaled = amount * scale;
    let displayAmount;
    if (scaled % 1 === 0) {
      displayAmount = String(scaled);
    } else if ((scaled * 2) % 1 === 0) {
      displayAmount = (scaled * 2 / 2).toFixed(1).replace('.5', '½').replace('.0', '');
    } else if ((scaled * 4) % 1 === 0) {
      const quarters = ['', '¼', '½', '¾'];
      const whole = Math.floor(scaled);
      const quarter = Math.round((scaled - whole) * 4);
      displayAmount = whole > 0 ? whole + quarters[quarter] : quarters[quarter];
    } else {
      displayAmount = scaled.toFixed(1).replace('.0', '');
    }
    return displayAmount + ' ' + unit;
  }

  function updateServingsDisplay() {
    if (servingsDisplay) servingsDisplay.textContent = currentServings;
  }

  function renderIngredients() {
    const sections = ['marinade', 'dryRub', 'chicken'];
    sections.forEach(sectionKey => {
      const list = document.getElementById(sectionKey + 'List');
      if (!list) return;
      const items = ingredientsData[sectionKey] || [];
      list.innerHTML = items.map(item => {
        const isCompleted = completedIngredients.has(item.id);
        const amount = formatAmount(item.baseAmount, item.unit);
        const note = item.note ? '<span class="checklist-note">' + item.note + '</span>' : '';
        return '<li class="checklist-item ' + (isCompleted ? 'completed' : '') + '" data-id="' + item.id + '" role="checkbox" aria-checked="' + isCompleted + '" tabindex="0"><div class="checklist-checkbox"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg></div><div class="checklist-content"><span class="checklist-label">' + item.name + '</span><span class="checklist-amount">' + amount + '</span>' + note + '</div></li>';
      }).join('');
    });
  }

  function renderSteps() {
    const list = document.getElementById('stepsList');
    if (!list) return;
    list.innerHTML = stepsData.map(step => {
      const isCompleted = completedSteps.has(step.id);
      const timer = step.timer;
      const timerLabel = timer ? timer.label : '';
      const timerSeconds = timer ? timer.seconds : 0;
      const tipsHtml = step.tips ? step.tips.map(tip => '<span class="step-tip">' + tip + '</span>').join('') : '';
      return '<li class="step-item ' + (isCompleted ? 'completed' : '') + '" data-id="' + step.id + '"><div class="step-header"><h3 class="step-title">' + step.title + '</h3>' + (timer ? '<button class="step-timer" data-step-id="' + step.id + '" data-seconds="' + timerSeconds + '" aria-label="Start ' + timerLabel + ' timer">' + timerLabel + ' <svg class="timer-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg></button>' : '') + '</div><p class="step-description">' + step.description + '</p><label class="step-checkbox"><input type="checkbox" ' + (isCompleted ? 'checked' : '') + ' aria-label="Mark step complete">Mark complete</label><div class="step-tips">' + tipsHtml + '</div></li>';
    }).join('');
    restoreTimers();
  }
"""