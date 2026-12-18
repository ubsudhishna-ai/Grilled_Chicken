# This script writes the complete script.js file
# We'll build the content in parts and write it

def write_script():
    parts = []
    
    # Part 1: Data and basic setup
    parts.append('''// Grilled Chicken Guide - Complete Implementation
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
''')
    
    with open(r'c:\Projects\Grilled_Chicken\script.js', 'w', encoding='utf-8') as f:
        f.write('\n'.join(parts))
    print("Part 1 written")

if __name__ == '__main__':

    # Part 2: Core functions (init, progress, scaling, rendering)
    parts.append('''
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

    # Part 3a: Timer functions
    parts.append('''
  function formatTime(seconds) {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    if (mins > 0 && secs > 0) return mins + ':' + String(secs).padStart(2, '0');
    if (mins > 0) return mins + ':00';
    return '0:' + String(secs).padStart(2, '0');
  }

  function startTimer(stepId, seconds, button) {
    const endTime = Date.now() + seconds * 1000;
    const intervalId = setInterval(() => updateTimerDisplay(stepId, endTime, button), 1000);
    activeTimers.set(stepId, { intervalId: intervalId, endTime: endTime, originalSeconds: seconds });
    button.classList.add('running');
    button.classList.remove('completed');
    button.setAttribute('aria-label', 'Timer running: ' + formatTime(seconds) + ' remaining');
    updateTimerDisplay(stepId, endTime, button);
    saveTimerState();
  }

  function updateTimerDisplay(stepId, endTime, button) {
    const remaining = Math.max(0, Math.ceil((endTime - Date.now()) / 1000));
    Array.from(button.childNodes).forEach(node => {
      if (node.nodeType === Node.TEXT_NODE && node.textContent.trim() && node.textContent.includes(':')) {
        node.textContent = ' ' + formatTime(remaining) + ' ';
      }
    });
    button.setAttribute('aria-label', 'Timer running: ' + formatTime(remaining) + ' remaining');
    if (remaining <= 0) {
      completeTimer(stepId, button);
    }
  }

  function completeTimer(stepId, button) {
    const timerData = activeTimers.get(stepId);
    if (timerData) {
      clearInterval(timerData.intervalId);
      activeTimers.delete(stepId);
    }
    button.classList.remove('running');
    button.classList.add('completed');
    button.disabled = true;
    button.innerHTML = '<svg class="timer-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg> Done';
    showTimerModal('Step "' + getStepTitle(stepId) + '" timer complete!');
    saveTimerState();
  }

  function getStepTitle(stepId) {
    const step = stepsData.find(s => s.id === stepId);
    return step ? step.title : 'Step';
  }

  function restoreTimers() {
    try {
      const saved = JSON.parse(localStorage.getItem('grilledChickenTimers') || '{}');
      const now = Date.now();
      Object.entries(saved).forEach(([stepId, data]) => {
        const remaining = Math.ceil((data.endTime - now) / 1000);
        const button = document.querySelector('.step-timer[data-step-id="' + stepId + '"]');
        if (button && remaining > 0) {
          startTimer(stepId, remaining, button);
        } else if (button && remaining <= 0) {
          completeTimer(stepId, button);
        }
      });
    } catch (e) {
      console.warn('Failed to restore timers:', e);
    }
  }

  function saveTimerState() {
    const state = {};
    activeTimers.forEach((data, stepId) => {
      state[stepId] = { endTime: data.endTime, originalSeconds: data.originalSeconds };
    });
    try {
      localStorage.setItem('grilledChickenTimers', JSON.stringify(state));
    } catch (e) {
      console.warn('Failed to save timer state:', e);
    }
  }

  function showTimerModal(message) {
    if (modalMessage) modalMessage.textContent = message;
    if (timerModal) timerModal.showModal();
  }
''')
    }).join('');
    restoreTimers();
  }
''')
    write_script()

    # Part 3b: Event listeners and toggle functions
    parts.append('''
  function setupEventListeners() {
    if (servingsSelect) {
      servingsSelect.addEventListener('change', (e) => {
        currentServings = parseInt(e.target.value, 10);
        updateServingsDisplay();
        renderIngredients();
        saveProgress();
      });
    }
    if (cookModeToggle) {
      cookModeToggle.addEventListener('click', () => {
        const isPressed = cookModeToggle.getAttribute('aria-pressed') === 'true';
        cookModeToggle.setAttribute('aria-pressed', String(!isPressed));
        document.documentElement.setAttribute('data-cook-mode', String(!isPressed));
        applyCookMode();
      });
    }
    if (resetDataLink) {
      resetDataLink.addEventListener('click', (e) => {
        e.preventDefault();
        if (confirm('Reset all progress? This clears checklists, timers, and servings.')) {
          resetProgress();
          localStorage.removeItem('grilledChickenTimers');
          activeTimers.forEach(data => clearInterval(data.intervalId));
          activeTimers.clear();
          renderSteps();
        }
      });
    }
    if (modalClose) modalClose.addEventListener('click', () => timerModal.close());
    if (timerModal) timerModal.addEventListener('click', (e) => { if (e.target === timerModal) timerModal.close(); });
    document.addEventListener('click', (e) => {
      const ingredientItem = e.target.closest('.checklist-item');
      if (ingredientItem && !e.target.closest('button')) {
        const id = ingredientItem.dataset.id;
        toggleIngredient(id, ingredientItem);
      }
      const timerBtn = e.target.closest('.step-timer:not(.running):not(.completed)');
      if (timerBtn) {
        const stepId = timerBtn.dataset.stepId;
        const seconds = parseInt(timerBtn.dataset.seconds, 10);
        startTimer(stepId, seconds, timerBtn);
      }
      const stepCheckbox = e.target.closest('.step-checkbox input[type="checkbox"]');
      if (stepCheckbox) {
        const stepItem = stepCheckbox.closest('.step-item');
        const stepId = stepItem.dataset.id;
        toggleStep(stepId, stepItem, stepCheckbox.checked);
      }
      const stepItem = e.target.closest('.step-item');
      if (stepItem && !e.target.closest('.step-timer') && !e.target.closest('.step-checkbox')) {
        const stepId = stepItem.dataset.id;
        const checkbox = stepItem.querySelector('.step-checkbox input');
        checkbox.checked = !checkbox.checked;
        toggleStep(stepId, stepItem, checkbox.checked);
      }
    });
    document.addEventListener('keydown', (e) => {
      const ingredientItem = e.target.closest('.checklist-item');
      if (ingredientItem && (e.key === 'Enter' || e.key === ' ')) {
        e.preventDefault();
        const id = ingredientItem.dataset.id;
        toggleIngredient(id, ingredientItem);
      }
    });
  }

  function toggleIngredient(id, element) {
    const isCompleted = completedIngredients.has(id);
    if (isCompleted) {
      completedIngredients.delete(id);
      element.classList.remove('completed');
      element.setAttribute('aria-checked', 'false');
    } else {
      completedIngredients.add(id);
      element.classList.add('completed');
      element.setAttribute('aria-checked', 'true');
    }
    saveProgress();
  }

  function toggleStep(id, element, completed) {
    if (completed) {
      completedSteps.add(id);
      element.classList.add('completed');
    } else {
      completedSteps.delete(id);
      element.classList.remove('completed');
    }
    saveProgress();
  }

  function applyCookMode() {
    const isCookMode = document.documentElement.getAttribute('data-cook-mode') === 'true';
    if (cookModeToggle) cookModeToggle.setAttribute('aria-pressed', String(isCookMode));
  }

    # Part 4: Builder modal logic
    parts.append('''
  let currentBuilderStep = 1;
  const totalBuilderSteps = 5;
  const builderForm = document.getElementById('recipeBuilderForm');
  const builderSteps = document.querySelectorAll('.builder-step');
  const builderPrev = document.getElementById('builderPrev');
  const builderNext = document.getElementById('builderNext');
  const builderSubmit = document.getElementById('builderSubmit');
  const builderStepIndicator = document.getElementById('builderStepIndicator');
  const builderProgressFill = document.getElementById('builderProgressFill');
  const spiceRange = document.getElementById('spiceRange');
  const spiceValue = document.getElementById('spiceValue');
  const builderServingsSelect = document.getElementById('servingsSelect');

  const cutCookTimes = { breast: '10-12 min', thigh: '25-30 min', drumstick: '25-30 min', wing: '20-25 min', whole: '60-90 min', tender: '6-8 min' };
  const flavorLabels = { 'herb-garlic': 'Herb & Garlic', 'lemon-herb': 'Lemon & Herb', 'smoky-bbq': 'Smoky BBQ', 'spicy-cajun': 'Spicy Cajun', 'asian-ginger': 'Asian Ginger-Soy', 'mediterranean': 'Mediterranean', 'honey-mustard': 'Honey Mustard', 'custom': 'Custom' };
  const equipmentLabels = { 'gas-grill': 'Gas Grill', 'charcoal-grill': 'Charcoal Grill', 'pellet-grill': 'Pellet Smoker', 'oven-broiler': 'Oven Broiler', 'cast-iron': 'Cast Iron Skillet', 'air-fryer': 'Air Fryer' };
  const spiceLabels = ['Mild', 'Low', 'Medium', 'High', 'Fiery'];

  function showBuilderStep(step) {
    builderSteps.forEach(s => {
      const stepNum = parseInt(s.dataset.step, 10);
      s.classList.toggle('active', stepNum === step);
    });
    currentBuilderStep = step;
    updateBuilderNav();
    updateBuilderProgress();
  }

  function updateBuilderNav() {
    if (builderPrev) builderPrev.disabled = currentBuilderStep === 1;
    if (builderNext) builderNext.style.display = currentBuilderStep === totalBuilderSteps ? 'none' : 'inline-flex';
    if (builderSubmit) builderSubmit.style.display = currentBuilderStep === totalBuilderSteps ? 'inline-flex' : 'none';
    if (builderStepIndicator) builderStepIndicator.textContent = 'Step ' + currentBuilderStep + ' of ' + totalBuilderSteps;
  }

  function updateBuilderProgress() {
    const progress = (currentBuilderStep / totalBuilderSteps) * 100;
    if (builderProgressFill) builderProgressFill.style.width = progress + '%';
    if (builderProgressFill && builderProgressFill.parentElement) builderProgressFill.parentElement.setAttribute('aria-valuenow', Math.round(progress));
  }

  function validateStep(step) {
    const fieldset = document.querySelector('.builder-step[data-step="' + step + '"]');
    if (!fieldset) return true;
    const requiredInputs = fieldset.querySelectorAll('[required]');
    for (const input of requiredInputs) { if (!input.value) { input.focus(); return false; } }
    if (step === 1) { return !!fieldset.querySelector('input[name="cut"]:checked'); }
    if (step === 3) { return !!fieldset.querySelector('input[name="equipment"]:checked'); }
    return true;
  }

  function goToStep(step) { if (step < 1 || step > totalBuilderSteps) return; if (step > currentBuilderStep && !validateStep(currentBuilderStep)) return; showBuilderStep(step); }
  function updateSpiceLabel() { const val = parseInt(spiceRange.value, 10); if (spiceValue) spiceValue.textContent = spiceLabels[val - 1]; }
  function updateSummary() { const formData = new FormData(builderForm); const cut = formData.get('cut'); const flavor = formData.get('flavor'); const equipment = formData.get('equipment'); const servings = formData.get('servings') || '4'; const spice = parseInt(formData.get('spice') || '3', 10); let totalTime = cutCookTimes[cut] || '20-30 min'; if (equipment === 'oven-broiler' || equipment === 'air-fryer' || equipment === 'cast-iron') totalTime = '15-25 min'; else if (equipment === 'pellet-grill') totalTime = '45-60 min'; const summaryCut = document.getElementById('summaryCut'); const summaryFlavor = document.getElementById('summaryFlavor'); const summaryMethod = document.getElementById('summaryMethod'); const summaryServings = document.getElementById('summaryServings'); const summaryTime = document.getElementById('summaryTime'); const summaryHeat = document.getElementById('summaryHeat'); if (summaryCut) summaryCut.textContent = cut ? cut.charAt(0).toUpperCase() + cut.slice(1) : '—'; if (summaryFlavor) summaryFlavor.textContent = flavor ? flavorLabels[flavor] : '—'; if (summaryMethod) summaryMethod.textContent = equipment ? equipmentLabels[equipment] : '—'; if (summaryServings) summaryServings.textContent = servings; if (summaryTime) summaryTime.textContent = totalTime; if (summaryHeat) summaryHeat.textContent = spiceLabels[spice - 1]; }

  function generateRecipe() { const formData = new FormData(builderForm); const recipeData = {}; for (const [key, value] of formData.entries()) { if (recipeData[key]) { if (!Array.isArray(recipeData[key])) recipeData[key] = [recipeData[key]]; recipeData[key].push(value); } else { recipeData[key] = value; } } localStorage.setItem('grilledChickenRecipe', JSON.stringify(recipeData)); const modal = document.getElementById('builderModal'); if (modal) modal.close(); const servings = parseInt(recipeData.servings || '4', 10); currentServings = servings; if (servingsSelect) servingsSelect.value = String(servings); updateServingsDisplay(); renderIngredients(); saveProgress(); renderMainContent(recipeData); }
''')
''')