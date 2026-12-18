// The Ultimate Grilled Chicken - interactive recipe builder
(function () {
  'use strict';

  const cutDetails = {
    breast: { label: 'Boneless Breast', time: '10-12 min', temp: 165 },
    thigh: { label: 'Bone-in Thigh', time: '25-30 min', temp: 165 },
    drumstick: { label: 'Drumsticks', time: '25-30 min', temp: 165 },
    wing: { label: 'Wings', time: '20-25 min', temp: 165 },
    whole: { label: 'Whole Chicken', time: '60-90 min', temp: 165 },
    tender: { label: 'Tenders / Strips', time: '6-8 min', temp: 165 }
  };

  const flavorDetails = {
    'herb-garlic': {
      label: 'Herb & Garlic',
      ingredients: [
        { name: 'Lemon juice', amount: 30, unit: 'ml' },
        { name: 'Garlic cloves, minced', amount: 4, unit: 'cloves' },
        { name: 'Fresh rosemary, chopped', amount: 2, unit: 'tbsp' },
        { name: 'Fresh thyme leaves', amount: 1, unit: 'tbsp' },
        { name: 'Honey', amount: 15, unit: 'ml' }
      ]
    },
    'lemon-herb': {
      label: 'Lemon & Herb',
      ingredients: [
        { name: 'Lemon juice', amount: 45, unit: 'ml' },
        { name: 'Lemon zest', amount: 1, unit: 'tsp' },
        { name: 'Garlic cloves, minced', amount: 3, unit: 'cloves' },
        { name: 'Fresh parsley, chopped', amount: 2, unit: 'tbsp' },
        { name: 'Dried oregano', amount: 1, unit: 'tsp' }
      ]
    },
    'smoky-bbq': {
      label: 'Smoky BBQ',
      ingredients: [
        { name: 'BBQ sauce', amount: 120, unit: 'ml' },
        { name: 'Smoked paprika', amount: 1, unit: 'tbsp' },
        { name: 'Brown sugar', amount: 1, unit: 'tbsp' },
        { name: 'Garlic powder', amount: 1, unit: 'tsp' }
      ]
    },
    'spicy-cajun': {
      label: 'Spicy Cajun',
      ingredients: [
        { name: 'Cajun seasoning', amount: 2, unit: 'tbsp' },
        { name: 'Hot sauce', amount: 30, unit: 'ml' },
        { name: 'Garlic cloves, minced', amount: 3, unit: 'cloves' },
        { name: 'Smoked paprika', amount: 1, unit: 'tsp' }
      ]
    },
    'asian-ginger': {
      label: 'Asian Ginger-Soy',
      ingredients: [
        { name: 'Soy sauce', amount: 45, unit: 'ml' },
        { name: 'Rice vinegar', amount: 15, unit: 'ml' },
        { name: 'Honey', amount: 15, unit: 'ml' },
        { name: 'Fresh ginger, grated', amount: 1, unit: 'tbsp' },
        { name: 'Sesame oil', amount: 15, unit: 'ml' }
      ]
    },
    mediterranean: {
      label: 'Mediterranean',
      ingredients: [
        { name: 'Lemon juice', amount: 30, unit: 'ml' },
        { name: 'Garlic cloves, minced', amount: 3, unit: 'cloves' },
        { name: 'Dried oregano', amount: 2, unit: 'tsp' },
        { name: 'Fresh parsley, chopped', amount: 2, unit: 'tbsp' },
        { name: 'Lemon zest', amount: 1, unit: 'tsp' }
      ]
    },
    'honey-mustard': {
      label: 'Honey Mustard',
      ingredients: [
        { name: 'Dijon mustard', amount: 45, unit: 'ml' },
        { name: 'Honey', amount: 30, unit: 'ml' },
        { name: 'Lemon juice', amount: 15, unit: 'ml' },
        { name: 'Dried dill', amount: 1, unit: 'tbsp' },
        { name: 'Garlic cloves, minced', amount: 2, unit: 'cloves' }
      ]
    },
    custom: {
      label: 'Custom',
      ingredients: [
        { name: 'Smoked paprika', amount: 1, unit: 'tbsp' },
        { name: 'Garlic powder', amount: 1, unit: 'tsp' },
        { name: 'Onion powder', amount: 1, unit: 'tsp' },
        { name: 'Brown sugar', amount: 1, unit: 'tsp' }
      ]
    }
  };

  const equipmentLabels = {
    'gas-grill': 'Gas Grill',
    'charcoal-grill': 'Charcoal Grill',
    'pellet-grill': 'Pellet Smoker',
    'oven-broiler': 'Oven Broiler',
    'cast-iron': 'Cast Iron Skillet',
    'air-fryer': 'Air Fryer'
  };

  const sideLabels = {
    'grilled-veg': 'Grilled Vegetables',
    corn: 'Grilled Corn',
    'potato-salad': 'Potato Salad',
    coleslaw: 'Creamy Coleslaw',
    'baked-beans': 'Baked Beans',
    'mac-cheese': 'Mac & Cheese',
    'green-salad': 'Mixed Green Salad',
    'garlic-bread': 'Garlic Bread',
    'rice-pilaf': 'Herb Rice Pilaf',
    watermelon: 'Watermelon Wedges'
  };

  let builderStep = 1;
  let timerInterval = null;
  let timerRemaining = 0;
  let activeTimerButton = null;
  let currentRecipeText = '';

  const modal = document.getElementById('builderModal');
  const form = document.getElementById('recipeBuilderForm');
  const prevButton = document.getElementById('builderPrev');
  const nextButton = document.getElementById('builderNext');
  const submitButton = document.getElementById('builderSubmit');
  const stepIndicator = document.getElementById('builderStepIndicator');
  const progressFill = document.getElementById('builderProgressFill');
  const spiceRange = document.getElementById('spiceRange');
  const spiceValue = document.getElementById('spiceValue');

  function showBuilderStep(step) {
    builderStep = step;
    document.querySelectorAll('.builder-step').forEach((fieldset) => {
      fieldset.classList.toggle('active', Number(fieldset.dataset.step) === step);
    });

    prevButton.disabled = step === 1;
    nextButton.style.display = step === 5 ? 'none' : 'inline-flex';
    submitButton.style.display = step === 5 ? 'inline-flex' : 'none';
    stepIndicator.textContent = 'Step ' + step + ' of 5';
    progressFill.style.width = (step * 20) + '%';
    progressFill.parentElement.setAttribute('aria-valuenow', String(step * 20));
    if (step === 5) updateSummary();
  }

  function updateSpiceLabel() {
    const labels = ['Mild', 'Low', 'Medium', 'High', 'Fiery'];
    spiceValue.textContent = labels[Number(spiceRange.value) - 1];
  }

  function updateSummary() {
    const data = getFormData();
    const cut = cutDetails[data.cut];
    const flavor = flavorDetails[data.flavor];
    const heat = ['Mild', 'Low', 'Medium', 'High', 'Fiery'][data.spice - 1];
    document.getElementById('summaryCut').textContent = cut.label;
    document.getElementById('summaryFlavor').textContent = flavor.label;
    document.getElementById('summaryMethod').textContent = equipmentLabels[data.equipment];
    document.getElementById('summaryServings').textContent = String(data.servings);
    document.getElementById('summaryTime').textContent = getTotalTime(data);
    document.getElementById('summaryHeat').textContent = heat;
  }

  function getCookTime(data) {
    const equipmentTimes = {
      'pellet-grill': {
        breast: '35-45 min', thigh: '60-75 min', drumstick: '60-75 min',
        wing: '45-60 min', whole: '2-3 hours', tender: '20-30 min'
      },
      'oven-broiler': {
        breast: '12-16 min', thigh: '30-40 min', drumstick: '30-40 min',
        wing: '25-35 min', whole: '75-100 min', tender: '8-10 min'
      },
      'cast-iron': {
        breast: '12-16 min', thigh: '20-25 min', drumstick: '25-30 min',
        wing: '18-22 min', whole: '60-90 min', tender: '6-8 min'
      },
      'air-fryer': {
        breast: '16-20 min', thigh: '22-26 min', drumstick: '22-26 min',
        wing: '18-22 min', whole: '55-70 min', tender: '8-10 min'
      }
    };
    const methodTimes = equipmentTimes[data.equipment];
    return methodTimes ? methodTimes[data.cut] : cutDetails[data.cut].time;
  }

  function getTotalTime(data) {
    const cookTime = getCookTime(data);
    const values = cookTime.match(/\d+/g).map(Number);
    const cookMin = cookTime.includes('hour') ? values[0] * 60 : values[0];
    const cookMax = cookTime.includes('hour') ? values[1] * 60 : (values[1] || values[0]);
    const preparation = (data.cut === 'whole' ? 25 : 15) + 30;
    const formatDuration = (minutes) => {
      const hours = Math.floor(minutes / 60);
      const remainder = minutes % 60;
      return hours ? hours + ' hr' + (remainder ? ' ' + remainder + ' min' : '') : minutes + ' min';
    };
    return formatDuration(cookMin + preparation) + '-' + formatDuration(cookMax + preparation);
  }

  function getFormData() {
    const data = new FormData(form);
    return {
      cut: data.get('cut') || 'breast',
      flavor: data.get('flavor') || 'herb-garlic',
      spice: Number(data.get('spice') || 3),
      diets: data.getAll('diet'),
      equipment: data.get('equipment') || 'gas-grill',
      doneness: data.get('doneness') || 'juicy',
      servings: Number(document.getElementById('servingsSelect').value),
      sides: Array.from(document.getElementById('sidesSelect').selectedOptions).map((option) => option.value)
    };
  }

  function formatAmount(amount, servings, unit) {
    const scaled = amount * (servings / 4);
    if (unit === 'ml' || unit === 'kg') {
      return String(Math.round(scaled * 10) / 10);
    }
    if (scaled >= 1 && scaled % 1 === 0) return String(scaled);
    if (scaled >= 0.25 && (scaled * 4) % 1 === 0) {
      const whole = Math.floor(scaled);
      const quarter = Math.round((scaled - whole) * 4);
      const fractions = ['', '¼', '½', '¾'];
      return (whole ? whole + ' ' : '') + fractions[quarter];
    }
    return String(Math.round(scaled * 10) / 10);
  }

  function escapeHtml(value) {
    const element = document.createElement('span');
    element.textContent = value;
    return element.innerHTML;
  }

  function getIngredients(data) {
    const ingredients = [
      {
        name: data.cut === 'whole' ? 'Whole chicken, spatchcocked' : cutDetails[data.cut].label,
        amount: data.cut === 'whole' ? 1.8 : 4,
        unit: data.cut === 'whole' ? 'kg' : 'pieces'
      },
      { name: 'Olive oil', amount: 60, unit: 'ml' },
      { name: 'Kosher salt', amount: data.diets.includes('low-sodium') ? 1 : 2, unit: 'tsp' },
      { name: 'Black pepper', amount: 1, unit: 'tsp' }
    ].concat(flavorDetails[data.flavor].ingredients.map((ingredient) => Object.assign({}, ingredient)));

    if (data.spice > 1) {
      const heatAmounts = [0, 0.25, 0.5, 0.75, 1];
      ingredients.push({ name: 'Cayenne pepper', amount: heatAmounts[data.spice - 1], unit: 'tsp' });
    }

    return ingredients.map((ingredient) => {
      const glutenFree = data.diets.includes('gluten-free');
      const keto = data.diets.includes('keto');
      const lowSodium = data.diets.includes('low-sodium');
      let name = ingredient.name;
      if (name === 'Soy sauce') {
        name = glutenFree
          ? (lowSodium ? 'Low-sodium gluten-free tamari' : 'Gluten-free tamari')
          : (lowSodium ? 'Low-sodium soy sauce' : name);
      }
      if (name === 'BBQ sauce') {
        name = keto
          ? (glutenFree ? 'Sugar-free gluten-free BBQ sauce' : 'Sugar-free BBQ sauce')
          : (glutenFree ? 'Certified gluten-free BBQ sauce' : name);
      }
      if (name === 'Cajun seasoning' && glutenFree) name = 'Certified gluten-free Cajun seasoning';
      if (keto && name === 'Honey') name = 'Keto-friendly sweetener';
      if (keto && name === 'Brown sugar') name = 'Brown sugar substitute';
      return {
        name: name,
        amount: formatAmount(ingredient.amount, data.servings, ingredient.unit) + ' ' + ingredient.unit
      };
    });
  }

  function getCutInstructions(cut) {
    const instructions = {
      breast: 'Pound the thick end to an even thickness for consistent cooking; turn once halfway through.',
      thigh: 'Position skin-side down first when possible to render and brown; avoid scorching.',
      drumstick: 'Turn several times for even browning and move away from direct flame if the skin darkens too quickly.',
      wing: 'Arrange in a single layer, turn halfway through, and crisp the skin at the end.',
      whole: 'Spatchcock the chicken by removing the backbone and pressing it flat; keep the skin facing up while it finishes.',
      tender: 'Arrange in a single layer and remove promptly once the internal temperature reaches the target.'
    };
    return instructions[cut];
  }

  function getEquipmentInstructions(equipment, cut) {
    if (equipment === 'air-fryer' && cut === 'whole') {
      return 'Preheat the air fryer to 360°F/182°C. Use this method only if the spatchcocked bird fits with clearance around it; otherwise use an oven or grill.';
    }
    if (equipment === 'cast-iron' && cut === 'whole') {
      return 'Sear the spatchcocked chicken skin-side down in a large oven-safe skillet, then transfer the skillet to a 375°F/190°C oven to finish.';
    }
    const instructions = {
      'gas-grill': 'Preheat the gas grill to medium-high (about 400-450°F/204-232°C) and set up direct and indirect heat zones. Oil clean grates.',
      'charcoal-grill': 'Arrange hot coals on one side for direct heat and leave the other side clear for indirect cooking. Aim for 400-450°F/204-232°C.',
      'pellet-grill': 'Preheat the pellet smoker to 375°F/190°C. Use the center of the grate and keep the lid closed between checks.',
      'oven-broiler': 'Preheat the broiler and position a rack 6 inches below the element. Broil to brown, then switch the oven to 375°F/190°C to finish cooking; turn halfway through.',
      'cast-iron': 'Preheat a lightly oiled cast-iron skillet over medium-high heat. Sear in batches without crowding; finish bone-in cuts covered on lower heat.',
      'air-fryer': 'Preheat the air fryer to 380°F/193°C. Arrange chicken in a single layer with space around each piece; turn halfway through.'
    };
    return instructions[equipment];
  }

  function renderRecipe() {
    const data = getFormData();
    const cut = cutDetails[data.cut];
    const flavor = flavorDetails[data.flavor];
    const heat = ['Mild', 'Low', 'Medium', 'High', 'Fiery'][data.spice - 1];
    const targetTemp = data.doneness === 'well-done' ? 175 : (data.cut === 'thigh' || data.cut === 'drumstick' ? 175 : cut.temp);
    const cookTime = getCookTime(data);
    const prepTime = data.cut === 'whole' ? 25 : 15;
    const ingredients = getIngredients(data);

    const sideText = data.sides.length
      ? data.sides.map((side) => sideLabels[side]).join(', ')
      : 'Grilled vegetables or a fresh green salad';

    const dietText = data.diets.length
      ? data.diets.map((diet) => diet.replace(/-/g, ' ').replace(/\b\w/g, (letter) => letter.toUpperCase())).join(', ')
      : 'No dietary restrictions';

    const dietNotes = [];
    if (data.diets.includes('gluten-free')) dietNotes.push('Use certified gluten-free sauces and seasonings.');
    if (data.diets.includes('dairy-free')) dietNotes.push('This recipe contains no dairy ingredients.');
    if (data.diets.includes('low-sodium')) dietNotes.push('Reduced salt is used; taste before adding more.');
    if (data.diets.includes('keto')) dietNotes.push('Use the listed sugar-free or keto-friendly substitutions.');

    let cookInstruction = getCutInstructions(data.cut);
    if (data.equipment === 'oven-broiler') cookInstruction = 'Broil until lightly browned, then finish at 375°F/190°C; turn halfway through the oven time. ' + cookInstruction;
    if (data.equipment === 'cast-iron') cookInstruction = 'Sear ' + cut.label.toLowerCase() + ' in the skillet, then lower the heat to finish evenly. ' + cookInstruction;
    if (data.equipment === 'air-fryer') cookInstruction = 'Air-fry ' + cut.label.toLowerCase() + ' in a single layer, turning halfway through. ' + cookInstruction;
    if (data.equipment === 'pellet-grill') {
      cookInstruction = data.cut === 'whole'
        ? 'Smoke the spatchcocked chicken skin-side up with the lid closed; no turning is needed unless it is cooking unevenly. ' + cookInstruction
        : 'Smoke ' + cut.label.toLowerCase() + ' with the lid closed, turning once if needed. ' + cookInstruction;
    }

    const steps = [
      {
        title: 'Prepare and marinate',
        text: 'Pat the chicken dry. Whisk the oil, salt, pepper, and ' + flavor.label + ' ingredients together; coat the chicken and refrigerate for 30 minutes. Discard marinade that touched raw chicken.',
        time: 30
      },
      {
        title: 'Preheat the ' + equipmentLabels[data.equipment],
        text: getEquipmentInstructions(data.equipment, data.cut),
        time: 10
      },
      {
        title: 'Cook the ' + cut.label.toLowerCase(),
        text: cookInstruction + ' Estimated cook time: ' + cookTime + '.',
        time: Number.parseInt(cookTime, 10)
      },
      {
        title: 'Check temperature, rest, and serve',
        text: 'Use an instant-read thermometer in the thickest part, away from bone. Chicken must reach at least 165°F/74°C; for this doneness choice, aim for ' + targetTemp + '°F/' + Math.round((targetTemp - 32) * 5 / 9) + '°C. Rest 5-10 minutes, then serve with ' + sideText + '.',
        time: 10
      }
    ];
    const cookTimerMinutes = Number.parseInt(cookTime, 10) * (cookTime.includes('hour') ? 60 : 1);
    steps[2].time = cookTimerMinutes;

    const title = 'Grilled ' + cut.label + ' with ' + flavor.label;
    currentRecipeText = [
      title,
      data.servings + ' servings | Prep: ' + prepTime + ' min | Marinate: 30 min | Cook: ' + cookTime,
      'Equipment: ' + equipmentLabels[data.equipment],
      'Target internal temperature: at least 165°F/74°C (recipe target: ' + targetTemp + '°F/' + Math.round((targetTemp - 32) * 5 / 9) + '°C)',
      'Heat: ' + heat,
      '',
      'INGREDIENTS',
      ...ingredients.map((ingredient) => '- ' + ingredient.amount + ' ' + ingredient.name),
      '',
      'INSTRUCTIONS',
      ...steps.map((step, index) => (index + 1) + '. ' + step.title + ': ' + step.text),
      '',
      'Dietary preferences: ' + dietText,
      ...dietNotes,
      'Suggested sides: ' + sideText
    ].join('\n');

    document.getElementById('main-content').innerHTML =
      '<header class="site-header">' +
        '<div class="header-content"><div class="header-left"><span class="logo-icon" aria-hidden="true">🍗</span><h1>Grilled Chicken</h1><span class="recipe-badge">Custom Recipe</span></div>' +
        '<div class="header-actions"><button type="button" class="rebuild-btn" id="rebuildBtn">Rebuild Recipe</button><button type="button" class="cook-mode-toggle" id="cookModeToggle" aria-pressed="false"><span class="toggle-text">Cook Mode</span></button></div></div>' +
      '</header>' +
      '<div class="main-content">' +
        '<section class="card recipe-hero">' +
          '<p class="eyebrow">Your custom recipe</p><h2>' + escapeHtml(title) + '</h2>' +
          '<div class="recipe-meta"><span><strong>' + data.servings + '</strong> servings</span><span><strong>' + prepTime + ' min</strong> prep</span><span><strong>30 min</strong> marinate</span><span><strong>' + escapeHtml(cookTime) + '</strong> cook</span><span><strong>' + targetTemp + '°F / ' + Math.round((targetTemp - 32) * 5 / 9) + '°C</strong> target</span><span><strong>' + escapeHtml(heat) + '</strong> heat</span></div>' +
        '</section>' +
        '<section class="card"><h2 class="card-title">Ingredients</h2><ul class="checklist">' +
          ingredients.map((item, index) =>
            '<li class="checklist-item" tabindex="0" role="checkbox" aria-checked="false" data-ingredient="' + index + '">' +
              '<span class="checklist-checkbox"><span aria-hidden="true">✓</span></span>' +
              '<span class="checklist-content"><span class="checklist-label">' + escapeHtml(item.name) + '</span></span>' +
              '<span class="checklist-amount">' + escapeHtml(item.amount) + '</span></li>'
          ).join('') +
        '</ul></section>' +
        '<section class="card"><h2 class="card-title">Method</h2><ol class="step-list">' +
          steps.map((step, index) =>
            '<li class="step-item" data-step="' + index + '">' +
              '<div class="step-header"><span class="step-number">' + (index + 1) + '</span><h3>' + escapeHtml(step.title) + '</h3>' +
              '<button type="button" class="step-timer" data-seconds="' + (step.time * 60) + '">' + step.time + ' min timer</button></div>' +
              '<p>' + escapeHtml(step.text) + '</p></li>'
          ).join('') +
        '</ol></section>' +
        '<section class="card details-grid"><div><h3>Equipment</h3><p>' + escapeHtml(equipmentLabels[data.equipment]) + '</p></div><div><h3>Preferences</h3><p>' + escapeHtml(dietText) + '</p>' + dietNotes.map((note) => '<p>' + escapeHtml(note) + '</p>').join('') + '</div><div><h3>Suggested sides</h3><p>' + escapeHtml(sideText) + '</p></div></section>' +
        '<div class="recipe-actions"><button type="button" class="btn btn-primary" id="copyRecipeBtn">Copy Recipe</button><button type="button" class="btn btn-secondary" id="buildAnotherBtn">Build Another</button><span id="copyStatus" role="status" aria-live="polite"></span></div>' +
        '<div class="timer-panel" id="timerPanel" hidden><span id="timerDisplay">0:00</span><button type="button" id="timerStop">Stop timer</button></div>' +
      '</div>';

    setupRecipeActions();
  }

  function setupRecipeActions() {
    document.getElementById('rebuildBtn').addEventListener('click', () => {
      modal.showModal();
      showBuilderStep(1);
    });
    document.getElementById('buildAnotherBtn').addEventListener('click', startNewRecipe);
    document.getElementById('copyRecipeBtn').addEventListener('click', copyRecipe);

    const cookToggle = document.getElementById('cookModeToggle');
    cookToggle.addEventListener('click', () => {
      const active = cookToggle.getAttribute('aria-pressed') !== 'true';
      cookToggle.setAttribute('aria-pressed', String(active));
      document.documentElement.setAttribute('data-cook-mode', String(active));
    });

    document.querySelectorAll('.checklist-item').forEach((item) => {
      item.addEventListener('click', () => {
        item.classList.toggle('completed');
        item.setAttribute('aria-checked', String(item.classList.contains('completed')));
      });
      item.addEventListener('keydown', (event) => {
        if (event.key === 'Enter' || event.key === ' ') {
          event.preventDefault();
          item.classList.toggle('completed');
          item.setAttribute('aria-checked', String(item.classList.contains('completed')));
        }
      });
    });

    document.querySelectorAll('.step-timer').forEach((button) => {
      button.addEventListener('click', () => startTimer(Number(button.dataset.seconds), button));
    });

    document.getElementById('timerStop').addEventListener('click', stopTimer);
  }

  function startNewRecipe() {
    stopTimer();
    form.reset();
    updateSpiceLabel();
    showBuilderStep(1);
    modal.showModal();
  }

  function copyRecipe() {
    const status = document.getElementById('copyStatus');
    status.textContent = '';
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(currentRecipeText).then(() => {
        status.textContent = 'Recipe copied to clipboard.';
      }, () => copyRecipeFallback(status));
      return;
    }
    copyRecipeFallback(status);
  }

  function copyRecipeFallback(status) {
    const textarea = document.createElement('textarea');
    textarea.value = currentRecipeText;
    textarea.setAttribute('readonly', '');
    textarea.style.position = 'fixed';
    textarea.style.opacity = '0';
    document.body.appendChild(textarea);
    textarea.select();

    let copied = false;
    try {
      copied = document.execCommand('copy');
    } catch (error) {
      status.textContent = 'Copy failed. Please select and copy the recipe text manually.';
    }
    textarea.remove();
    if (copied) status.textContent = 'Recipe copied to clipboard.';
    else if (!status.textContent) status.textContent = 'Copy is unavailable. Please select and copy the recipe text manually.';
  }

  function formatTimer(seconds) {
    return Math.floor(seconds / 60) + ':' + String(seconds % 60).padStart(2, '0');
  }

  function startTimer(seconds, button) {
    stopTimer();
    timerRemaining = seconds;
    activeTimerButton = button;
    const panel = document.getElementById('timerPanel');
    const display = document.getElementById('timerDisplay');
    panel.hidden = false;
    display.textContent = formatTimer(timerRemaining);
    button.textContent = 'Timer running';

    timerInterval = window.setInterval(() => {
      timerRemaining -= 1;
      display.textContent = formatTimer(Math.max(0, timerRemaining));
      if (timerRemaining <= 0) {
        stopTimer();
        button.textContent = 'Timer complete';
        display.textContent = '0:00';
        panel.hidden = false;
        panel.classList.add('timer-complete');
        window.setTimeout(() => panel.classList.remove('timer-complete'), 3000);
      }
    }, 1000);
  }

  function stopTimer() {
    if (timerInterval) window.clearInterval(timerInterval);
    timerInterval = null;
    if (activeTimerButton) {
      const minutes = Number(activeTimerButton.dataset.seconds) / 60;
      activeTimerButton.textContent = minutes + ' min timer';
    }
    activeTimerButton = null;
  }

  prevButton.addEventListener('click', () => showBuilderStep(builderStep - 1));
  nextButton.addEventListener('click', () => showBuilderStep(builderStep + 1));
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    if (!form.checkValidity()) {
      form.reportValidity();
      return;
    }
    renderRecipe();
    modal.close();
  });
  spiceRange.addEventListener('input', updateSpiceLabel);

  updateSpiceLabel();
  showBuilderStep(1);
  if (typeof modal.showModal === 'function') modal.showModal();
})();
