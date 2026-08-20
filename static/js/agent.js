(function () {
  var toggle = document.getElementById('agent-toggle');
  var panel = document.getElementById('agent-panel');
  var closeBtn = document.getElementById('agent-close');
  var muteBtn = document.getElementById('agent-mute');
  var micBtn = document.getElementById('agent-mic');
  var form = document.getElementById('agent-form');
  var input = document.getElementById('agent-input');
  var messagesEl = document.getElementById('agent-messages');
  var chips = document.querySelectorAll('.agent-chip');

  if (!toggle || !panel) return;

  var history = [];
  var voiceEnabled = true;
  var isOpen = false;

  /* -------------------- Panel open/close -------------------- */
  function openPanel() {
    panel.hidden = false;
    isOpen = true;
    toggle.setAttribute('aria-expanded', 'true');
    setTimeout(function () { input.focus(); }, 60);
  }
  function closePanel() {
    panel.hidden = true;
    isOpen = false;
    toggle.setAttribute('aria-expanded', 'false');
    stopSpeaking();
  }
  toggle.addEventListener('click', function () { isOpen ? closePanel() : openPanel(); });
  closeBtn.addEventListener('click', closePanel);

  /* -------------------- Text-to-speech -------------------- */
  var synth = window.speechSynthesis || null;

  function stopSpeaking() {
    if (synth) synth.cancel();
  }

  function speak(text) {
    if (!synth || !voiceEnabled || !text) return;
    stopSpeaking();
    var utter = new SpeechSynthesisUtterance(text);
    utter.rate = 1.02;
    utter.pitch = 1.0;
    var voices = synth.getVoices();
    var preferred = voices.find(function (v) { return /en(-|_)(IN|US|GB)/i.test(v.lang); });
    if (preferred) utter.voice = preferred;
    synth.speak(utter);
  }

  muteBtn.addEventListener('click', function () {
    voiceEnabled = !voiceEnabled;
    muteBtn.setAttribute('aria-pressed', String(voiceEnabled));
    muteBtn.innerHTML = voiceEnabled
      ? '<i class="bi bi-volume-up-fill"></i>'
      : '<i class="bi bi-volume-mute-fill"></i>';
    if (!voiceEnabled) stopSpeaking();
  });

  if (!synth) {
    muteBtn.style.display = 'none';
  }

  /* -------------------- Speech-to-text -------------------- */
  var SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  var recognition = null;
  var listening = false;

  if (SpeechRecognition) {
    recognition = new SpeechRecognition();
    recognition.lang = 'en-US';
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;

    recognition.onstart = function () {
      listening = true;
      micBtn.classList.add('listening');
      micBtn.setAttribute('aria-pressed', 'true');
    };
    recognition.onend = function () {
      listening = false;
      micBtn.classList.remove('listening');
      micBtn.setAttribute('aria-pressed', 'false');
    };
    recognition.onerror = function () {
      listening = false;
      micBtn.classList.remove('listening');
      micBtn.setAttribute('aria-pressed', 'false');
    };
    recognition.onresult = function (event) {
      var transcript = event.results[0][0].transcript;
      input.value = transcript;
      sendMessage(transcript);
    };

    micBtn.addEventListener('click', function () {
      if (listening) {
        recognition.stop();
      } else {
        stopSpeaking();
        try { recognition.start(); } catch (e) { /* already started */ }
      }
    });
  } else {
    micBtn.style.display = 'none';
  }

  /* -------------------- Chat logic -------------------- */
  function scrollToBottom() {
    messagesEl.scrollTop = messagesEl.scrollHeight;
  }

  function addMessage(role, text) {
    var wrap = document.createElement('div');
    wrap.className = 'agent-msg ' + (role === 'user' ? 'agent-msg-user' : 'agent-msg-bot');

    var avatar = document.createElement('div');
    avatar.className = 'agent-avatar';
    avatar.innerHTML = role === 'user' ? '<i class="bi bi-person-fill"></i>' : '<i class="bi bi-cpu"></i>';

    var bubble = document.createElement('div');
    bubble.className = 'agent-bubble';
    bubble.textContent = text;

    wrap.appendChild(avatar);
    wrap.appendChild(bubble);
    messagesEl.appendChild(wrap);
    scrollToBottom();
    return bubble;
  }

  function addTypingBubble() {
    var wrap = document.createElement('div');
    wrap.className = 'agent-msg agent-msg-bot';
    wrap.id = 'agent-typing';
    wrap.innerHTML =
      '<div class="agent-avatar"><i class="bi bi-cpu"></i></div>' +
      '<div class="agent-bubble typing"><span></span><span></span><span></span></div>';
    messagesEl.appendChild(wrap);
    scrollToBottom();
  }

  function removeTypingBubble() {
    var el = document.getElementById('agent-typing');
    if (el) el.remove();
  }

  function sendMessage(text) {
    text = (text || '').trim();
    if (!text) return;

    addMessage('user', text);
    history.push({ role: 'user', content: text });
    input.value = '';
    addTypingBubble();

    fetch(window.AGENT_CHAT_URL, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': window.CSRF_TOKEN
      },
      body: JSON.stringify({ message: text, history: history })
    })
      .then(function (res) { return res.json(); })
      .then(function (data) {
        removeTypingBubble();
        var reply = data.reply || "Sorry, I couldn't process that. Please try again.";
        addMessage('bot', reply);
        history.push({ role: 'assistant', content: reply });
        speak(reply);
      })
      .catch(function () {
        removeTypingBubble();
        var msg = "I'm having trouble connecting right now. Please try the contact form instead.";
        addMessage('bot', msg);
        speak(msg);
      });
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    sendMessage(input.value);
  });

  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      sendMessage(chip.dataset.q);
    });
  });
})();
